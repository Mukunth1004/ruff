# `redundant-super-arguments` (`UP008`)

```toml
target-version = "py315"
lint.select = ["UP008"]
```

## Redundant explicit `super` arguments

<!-- fmt:off -->

Inside a method, the current class and first parameter can be omitted from `super`. The
argument-removal fix is safe when it does not remove a comment.

```py
class Parent:
    def method(self):
        pass

    def wrong(self):
        pass


class Child(Parent):
    def method(self):
        parent = super()  # ok
        super().method()  # ok
        Parent.method(self)  # ok
        Parent.super(1, 2)  # ok

    def wrong(self):
        # snapshot: redundant-super-arguments
        parent = super(Child, self)  # wrong
        # snapshot: redundant-super-arguments
        super(Child, self).method  # wrong
        # snapshot: redundant-super-arguments
        super(
            Child,
            self,
        ).method()  # wrong
```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
  --> src/mdtest_snippet.py:18:23
   |
18 |         parent = super(Child, self)  # wrong
   |                       ^^^^^^^^^^^^^
help: Remove `super()` arguments
   |
17 |         # snapshot: redundant-super-arguments
   -         parent = super(Child, self)  # wrong
18 +         parent = super()  # wrong
19 |         # snapshot: redundant-super-arguments
   |


error[UP008]: Use `super()` instead of `super(__class__, self)`
  --> src/mdtest_snippet.py:20:14
   |
20 |         super(Child, self).method  # wrong
   |              ^^^^^^^^^^^^^
help: Remove `super()` arguments
   |
19 |         # snapshot: redundant-super-arguments
   -         super(Child, self).method  # wrong
20 +         super().method  # wrong
21 |         # snapshot: redundant-super-arguments
   |


error[UP008]: Use `super()` instead of `super(__class__, self)`
  --> src/mdtest_snippet.py:22:14
   |
22 |           super(
   |  ______________^
23 | |             Child,
24 | |             self,
25 | |         ).method()  # wrong
   | |_________^
help: Remove `super()` arguments
   |
21 |         # snapshot: redundant-super-arguments
   -         super(
   -             Child,
   -             self,
   -         ).method()  # wrong
22 +         super().method()  # wrong
23 |
   |
```

The explicit arguments are redundant only in an appropriate callable scope belonging to that
class.

```py


class BaseClass:
    def f(self):
        print("f")


def defined_outside(self):
    super(MyClass, self).f()  # CANNOT use super()


class MyClass(BaseClass):
    def normal(self):
        # snapshot: redundant-super-arguments
        super(MyClass, self).f()  # can use super()
        super().f()
```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
  --> src/mdtest_snippet.py:40:14
   |
40 |         super(MyClass, self).f()  # can use super()
   |              ^^^^^^^^^^^^^^^
help: Remove `super()` arguments
   |
39 |         # snapshot: redundant-super-arguments
   -         super(MyClass, self).f()  # can use super()
40 +         super().f()  # can use super()
41 |         super().f()
   |
```

Different class or argument names, comprehensions, and closures that capture an outer parameter
are not rewritten.

```py

    def different_class(self):
        super(BaseClass, self).f()  # CANNOT use super()

    def different_argument(self, other):
        super(MyClass, other).f()  # CANNOT use super()

    def comprehension_scope(self):
        [super(MyClass, self).f() for x in [1]]  # CANNOT use super()

    def comprehension_scope_set(self):
        {super(MyClass, self).f() for x in [1]}  # CANNOT use super()

    def comprehension_scope_generator(self):
        (super(MyClass, self).f() for x in [1])  # CANNOT use super()

    def comprehension_scope_dict(self):
        {True: super(MyClass, self).f() for x in [1]}  # CANNOT use super()

    def nested_comprehension_scope(self):
        [
            (
                [x for x in [1]],
                super(MyClass, self).f(),
            )
            for _ in [1]
```

A nested function whose own first parameter is the same `self` can use no-argument `super`.

```py
        ]  # CANNOT use super()

    def inner_functions(self):
        def outer_argument():
            super(MyClass, self).f()  # CANNOT use super()

        def inner_argument(self):
            # snapshot: redundant-super-arguments
            super(MyClass, self).f()  # can use super()
            super().f()

        outer_argument()
        inner_argument(self)
```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
  --> src/mdtest_snippet.py:76:18
   |
76 |             super(MyClass, self).f()  # can use super()
   |                  ^^^^^^^^^^^^^^^
help: Remove `super()` arguments
   |
75 |             # snapshot: redundant-super-arguments
   -             super(MyClass, self).f()  # can use super()
76 +             super().f()  # can use super()
77 |             super().f()
   |
```

A captured outer parameter in a lambda or a nested class does not qualify.

```py

    def lambda_closure(self):
        g = lambda: super(MyClass, self).f()  # CANNOT use super()
        g()

    def inner_class(self):
        class InnerClass:
            super(MyClass, self).f()  # CANNOT use super()

            def method(inner_self):
                super(MyClass, self).f()  # CANNOT use super()

        InnerClass().method()

    defined_outside = defined_outside
```

An ordinary dataclass method follows the same rule.

```py

from dataclasses import dataclass


@dataclass
class DataClass:
    def normal(self):
        # error: 14 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        super(DataClass, self).f()  # Error
        super().f()  # OK
```

A function outside a class remains unreported.

```py


@dataclass(slots=True)
def normal(self):
    super(DataClass, self).f()  # OK
    super().f()  # OK (`TypeError` in practice)


```

The injected `__class__` reference can also be omitted
([#18477](https://github.com/astral-sh/ruff/issues/18477)).

```py
class A:
    def foo(self):
        pass


class B(A):
    def bar(self):
        # snapshot: redundant-super-arguments
        super(__class__, self).foo()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:122:14
    |
122 |         super(__class__, self).foo()
    |              ^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
121 |         # snapshot: redundant-super-arguments
    -         super(__class__, self).foo()
122 +         super().foo()
123 |
    |
```

A locally shadowed `super` is not the builtin. A qualified `builtins.super` call also needs an
injected local `__class__` cell.

```py

class C:
    def f(self):
        super = print
        super(C, self)


import builtins


class C:
    def f(self):
        builtins.super(C, self)


```

Deleting comments attached to the arguments makes the fix unsafe
([#18533](https://github.com/astral-sh/ruff/issues/18533)).

```py
class ClassForCommentEnthusiasts(BaseClass):
    def with_comments(self):
        # snapshot: redundant-super-arguments
        super(
            # super helpful comment
            ClassForCommentEnthusiasts,
            self
        ).f()
```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:142:14
    |
142 |           super(
    |  ______________^
143 | |             # super helpful comment
144 | |             ClassForCommentEnthusiasts,
145 | |             self
146 | |         ).f()
    | |_________^
help: Remove `super()` arguments
    |
141 |         # snapshot: redundant-super-arguments
    -         super(
    -             # super helpful comment
    -             ClassForCommentEnthusiasts,
    -             self
    -         ).f()
142 +         super().f()
143 |         # snapshot: redundant-super-arguments
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
        # snapshot: redundant-super-arguments
        super(
            ClassForCommentEnthusiasts,
            # even more helpful comment
            self
        ).f()
```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:148:14
    |
148 |           super(
    |  ______________^
149 | |             ClassForCommentEnthusiasts,
150 | |             # even more helpful comment
151 | |             self
152 | |         ).f()
    | |_________^
help: Remove `super()` arguments
    |
147 |         # snapshot: redundant-super-arguments
    -         super(
    -             ClassForCommentEnthusiasts,
    -             # even more helpful comment
    -             self
    -         ).f()
148 +         super().f()
149 |         # snapshot: redundant-super-arguments
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
        # snapshot: redundant-super-arguments
        super(
            ClassForCommentEnthusiasts,
            self
            # also a comment
        ).f()


```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:154:14
    |
154 |           super(
    |  ______________^
155 | |             ClassForCommentEnthusiasts,
156 | |             self
157 | |             # also a comment
158 | |         ).f()
    | |_________^
help: Remove `super()` arguments
    |
153 |         # snapshot: redundant-super-arguments
    -         super(
    -             ClassForCommentEnthusiasts,
    -             self
    -             # also a comment
    -         ).f()
154 +         super().f()
155 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A call with extra keyword arguments is reported without a fix
([#19096](https://github.com/astral-sh/ruff/issues/19096)).

```py
class Ord(int):
    def __len__(self):
        # snapshot: redundant-super-arguments
        return super(Ord, self, uhoh=True, **{"error": True}).bit_length()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:164:21
    |
164 |         return super(Ord, self, uhoh=True, **{"error": True}).bit_length()
    |                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
```

For qualified calls, Ruff checks whether Python creates a local `__class__` cell
([#19357](https://github.com/astral-sh/ruff/issues/19357)).

```py

class ParentD:
    def f(self):
        print("D")

```

```py
class ChildD1(ParentD):
    def f(self):
        if False: __class__ # Python injects __class__ into scope
        # snapshot: redundant-super-arguments
        builtins.super(ChildD1, self).f()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:175:23
    |
175 |         builtins.super(ChildD1, self).f()
    |                       ^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
174 |         # snapshot: redundant-super-arguments
    -         builtins.super(ChildD1, self).f()
175 +         builtins.super().f()
176 |
    |
```

```py
class ChildD2(ParentD):
    def f(self):
        if False: super # Python injects __class__ into scope
        # error: 23 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        builtins.super(ChildD2, self).f()

```

```py
class ChildD3(ParentD):
    def f(self):
        # error: 23 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        builtins.super(ChildD3, self).f()
        super # Python injects __class__ into scope

```

An alias of the builtins module is recognized.

```py
import builtins as builtins_alias
class ChildD4(ParentD):
    def f(self):
        # snapshot: redundant-super-arguments
        builtins_alias.super(ChildD4, self).f()
        super # Python injects __class__ into scope

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:193:29
    |
193 |         builtins_alias.super(ChildD4, self).f()
    |                             ^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
192 |         # snapshot: redundant-super-arguments
    -         builtins_alias.super(ChildD4, self).f()
193 +         builtins_alias.super().f()
194 |         super # Python injects __class__ into scope
    |
```

Shadowing the bare name `super` does not prevent a qualified call from being recognized when the
class cell exists.

```py
class ChildD5(ParentD):
    def f(self):
        super = 1
        super # Python injects __class__ into scope
        # snapshot: redundant-super-arguments
        builtins.super(ChildD5, self).f()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:201:23
    |
201 |         builtins.super(ChildD5, self).f()
    |                       ^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
200 |         # snapshot: redundant-super-arguments
    -         builtins.super(ChildD5, self).f()
201 +         builtins.super().f()
202 |
    |
```

```py
class ChildD6(ParentD):
    def f(self):
        super: "Any"
        __class__ # Python injects __class__ into scope
        # error: 23 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        builtins.super(ChildD6, self).f()

```

Python can also create the cell through a nested function.

```py
class ChildD7(ParentD):
    def f(self):
        def x():
            __class__ # Python injects __class__ into scope
        # error: 23 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        builtins.super(ChildD7, self).f()

```

```py
class ChildD8(ParentD):
    def f(self):
        def x():
            super = 1
        super # Python injects __class__ into scope
        # error: 23 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        builtins.super(ChildD8, self).f()

```

```py
class ChildD9(ParentD):
    def f(self):
        def x():
            __class__ = 1
        __class__ # Python injects __class__ into scope
        # error: 23 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        builtins.super(ChildD9, self).f()

```

```py
class ChildD10(ParentD):
    def f(self):
        def x():
            __class__ = 1
        super # Python injects __class__ into scope
        # error: 23 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        builtins.super(ChildD10, self).f()


```

Qualified calls without a usable local class cell are not reported.

```py
class ParentI:
    def f(self):
        print("I")

class ChildI1(ParentI):
    def f(self):
        builtins.super(ChildI1, self).f() # no __class__ in the local scope


class ChildI2(ParentI):
    def b(self):
        x = __class__
        if False: super

    def f(self):
        self.b()
        builtins.super(ChildI2, self).f() # no __class__ in the local scope

class ChildI3(ParentI):
    def f(self):
```

A shadowed or annotation-only special name does not supply the implicit class cell.

```py
        if False: super
        def x(_):
            builtins.super(ChildI3, self).f() # no __class__ in the local scope
        x(None)

class ChildI4(ParentI):
    def f(self):
        super: "str"
        builtins.super(ChildI4, self).f() # no __class__ in the local scope

class ChildI5(ParentI):
    def f(self):
        super = 1
        __class__ = 3
        builtins.super(ChildI5, self).f() # no __class__ in the local scope

class ChildI6(ParentI):
    def f(self):
        __class__ = None
        __class__
        builtins.super(ChildI6, self).f() # no __class__ in the local scope

class ChildI7(ParentI):
```

An inner class has its own scope and does not create the needed cell for the enclosing method.

```py
    def f(self):
        __class__ = None
        super
        builtins.super(ChildI7, self).f()

class ChildI8(ParentI):
    def f(self):
        __class__: "Any"
        super
        builtins.super(ChildI8, self).f()

class ChildI9(ParentI):
    def f(self):
        class A:
            def foo(self):
                if False: super
                if False: __class__
        builtins.super(ChildI9, self).f()


```

A local variable that shadows the class name prevents the rewrite
([#20422](https://github.com/astral-sh/ruff/issues/20422)).

```py
class A:
    def f(self):
        return 1

class B(A):
    def f(self):
        return 2

class C(B):
    def f(self):
        C = B  # Local variable C shadows the class name
        return super(C, self).f()  # Should NOT trigger UP008


```

A local variable named `__class__` also prevents the rewrite
([#20491](https://github.com/astral-sh/ruff/issues/20491)).

```py
class A:
    def f(self):
        return 1

class B(A):
    def f(self):
        return 2

class C(B):
    def f(self):
        __class__ = B  # Local variable __class__ shadows the implicit __class__
        return super(__class__, self).f()  # Should NOT trigger UP008

class Base:
```

A fully qualified nested class name can match the enclosing class chain.

```py
    def __init__(self, foo):
        self.foo = foo


class Outer(Base):
    def __init__(self, foo):
        super().__init__(foo)  # Should not trigger UP008

    class Inner(Base):
        def __init__(self, foo):
            # snapshot: redundant-super-arguments
            super(Outer.Inner, self).__init__(foo)  # UP008: matches enclosing class chain


```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:344:18
    |
344 |             super(Outer.Inner, self).__init__(foo)  # UP008: matches enclosing class chain
    |                  ^^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
343 |             # snapshot: redundant-super-arguments
    -             super(Outer.Inner, self).__init__(foo)  # UP008: matches enclosing class chain
344 +             super().__init__(foo)  # UP008: matches enclosing class chain
345 |
    |
```

Bare and partially qualified names do not match nested classes
([#24001](https://github.com/astral-sh/ruff/issues/24001)).

```py
class CommonNesting:
    class C(Base):
        def __init__(self, foo):
            super(C, self).__init__(foo)  # Should NOT trigger UP008


class HigherLevelsOfNesting:
    class Inner:
        class C(Base):
            def __init__(self, foo):
                super(Inner.C, self).__init__(foo)  # Should NOT trigger UP008


```

A name referring to another class or an unrelated module prefix is not accepted.

```py
class Inner(Outer.Inner):
    def __init__(self, foo):
        super(Outer.Inner, self).__init__(foo)  # Should NOT trigger UP008

class Outer2:
    class Inner2(Base):
        def __init__(self, foo):
            super(some_module.Outer2.Inner2, self).__init__(foo)  # Should NOT trigger UP008

```

The entire class chain can have more than two segments.

```py
class A:
    class B:
        class C(Base):
            def __init__(self, foo):
                # snapshot: redundant-super-arguments
                super(A.B.C, self).__init__(foo)  # UP008: matches full chain

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:374:22
    |
374 |                 super(A.B.C, self).__init__(foo)  # UP008: matches full chain
    |                      ^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
373 |                 # snapshot: redundant-super-arguments
    -                 super(A.B.C, self).__init__(foo)  # UP008: matches full chain
374 +                 super().__init__(foo)  # UP008: matches full chain
375 |
    |
```

A mismatched segment does not identify the enclosing class.

```py
class Outer3:
    class Inner(Base):
        def __init__(self, foo):
            super(Wrong.Inner, self).__init__(foo)  # Should NOT trigger UP008


```

Whitespace before the call parentheses remains in the safe fix.

```py
class Whitespace(BaseClass):
    def f(self):
        # snapshot: redundant-super-arguments
        super (Whitespace, self).f()  # can use super()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:385:15
    |
385 |         super (Whitespace, self).f()  # can use super()
    |               ^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
384 |         # snapshot: redundant-super-arguments
    -         super (Whitespace, self).f()  # can use super()
385 +         super ().f()  # can use super()
386 |
    |
```

A class defined inside a function retains its nested class chain.

```py

def function_local():
    class LocalOuter:
        class LocalInner(BaseClass):
            def f(self):
                # snapshot: redundant-super-arguments
                super(LocalOuter.LocalInner, self).f()  # can use super()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:393:22
    |
393 |                 super(LocalOuter.LocalInner, self).f()  # can use super()
    |                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
392 |                 # snapshot: redundant-super-arguments
    -                 super(LocalOuter.LocalInner, self).f()  # can use super()
393 +                 super().f()  # can use super()
394 |
    |
```

A lambda assigned as a method can use its own first parameter.

```py

class LambdaMethod(BaseClass):
    # snapshot: redundant-super-arguments
    f = lambda self: super(LambdaMethod, self).f()  # can use super()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:398:27
    |
398 |     f = lambda self: super(LambdaMethod, self).f()  # can use super()
    |                           ^^^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
397 |     # snapshot: redundant-super-arguments
    -     f = lambda self: super(LambdaMethod, self).f()  # can use super()
398 +     f = lambda self: super().f()  # can use super()
399 |
    |
```

A class method can omit the class and `cls` arguments.

```py

class ClassMethod(BaseClass):
    @classmethod
    def f(cls):
        # snapshot: redundant-super-arguments
        super(ClassMethod, cls).f()  # can use super()

```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
   --> src/mdtest_snippet.py:405:14
    |
405 |         super(ClassMethod, cls).f()  # can use super()
    |              ^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
    |
404 |         # snapshot: redundant-super-arguments
    -         super(ClassMethod, cls).f()  # can use super()
405 +         super().f()  # can use super()
406 |
    |
```

An asynchronous method follows the same rule.

```py

class AsyncMethod(BaseClass):
    async def f(self):
        # error: 14 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
        super(AsyncMethod, self).f()  # can use super()

```

Whitespace is also preserved for qualified nested class names.

```py

class OuterWithWhitespace:
    class Inner(BaseClass):
        def f(self):
            # error: 19 [redundant-super-arguments] "Use `super()` instead of `super(__class__, self)`"
            super (OuterWithWhitespace.Inner, self).f()  # can use super()

```

<!-- fmt:on -->

## Keyword arguments to super

Ruff reports explicit class and instance arguments even when additional keywords are present,
but withholds the fix for calls with keyword arguments. Without keywords, Ruff safely removes
the explicit arguments.

<!-- fmt:off -->

```py
class ExampleWithKeywords:
    def method1(self):
        # snapshot: redundant-super-arguments
        super(ExampleWithKeywords, self, invalid=True).some_method()  # Should emit diagnostic but NOT be fixed
    
    def method2(self):
        # snapshot: redundant-super-arguments
        super(ExampleWithKeywords, self, **{"kwarg": "value"}).some_method()  # Should emit diagnostic but NOT be fixed
    
    def method3(self):
        # snapshot: redundant-super-arguments
        super(ExampleWithKeywords, self).some_method()  # Should be fixed - no keywords

# Keyword arguments require manual review.
```

```snapshot
error[UP008]: Use `super()` instead of `super(__class__, self)`
 --> src/mdtest_snippet.py:4:14
  |
4 |         super(ExampleWithKeywords, self, invalid=True).some_method()  # Should emit diagnostic but NOT be fixed
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments


error[UP008]: Use `super()` instead of `super(__class__, self)`
 --> src/mdtest_snippet.py:8:14
  |
8 |         super(ExampleWithKeywords, self, **{"kwarg": "value"}).some_method()  # Should emit diagnostic but NOT be fixed
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments


error[UP008]: Use `super()` instead of `super(__class__, self)`
  --> src/mdtest_snippet.py:12:14
   |
12 |         super(ExampleWithKeywords, self).some_method()  # Should be fixed - no keywords
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `super()` arguments
   |
11 |         # snapshot: redundant-super-arguments
   -         super(ExampleWithKeywords, self).some_method()  # Should be fixed - no keywords
12 +         super().some_method()  # Should be fixed - no keywords
13 |
   |
```

<!-- fmt:on -->
