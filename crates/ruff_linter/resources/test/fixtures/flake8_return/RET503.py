import _thread
import builtins
import os
import posix
import sys as std_sys
import typing
from posix import abort
from typing import NoReturn

import _winapi
import pytest
import typing_extensions
from pytest import xfail as py_xfail

# Functions that never return
def noreturn_exit(x):
    if x > 0:
        return 1
    exit()


def noreturn_quit(x):
    if x > 0:
        return 1
    quit()


def noreturn_builtins_exit(x):
    if x > 0:
        return 1
    builtins.exit()


def noreturn_builtins_quit(x):
    if x > 0:
        return 1
    builtins.quit()


def noreturn_os__exit(x):
    if x > 0:
        return 1
    os._exit(0)


def noreturn_os_abort(x):
    if x > 0:
        return 1
    os.abort()


def noreturn_posix__exit():
    if x > 0:
        return 1
    posix._exit()


def noreturn_posix_abort():
    if x > 0:
        return 1
    posix.abort()


def noreturn_posix_abort_2():
    if x > 0:
        return 1
    abort()


def noreturn_sys_exit():
    if x > 0:
        return 1
    std_sys.exit(0)


def noreturn_typing_assert_never():
    if x > 0:
        return 1
    typing.assert_never(0)


def noreturn_typing_extensions_assert_never():
    if x > 0:
        return 1
    typing_extensions.assert_never(0)


def noreturn__thread_exit():
    if x > 0:
        return 1
    _thread.exit(0)


def noreturn__winapi_exitprocess():
    if x > 0:
        return 1
    _winapi.ExitProcess(0)


def noreturn_pytest_exit():
    if x > 0:
        return 1
    pytest.exit("oof")


def noreturn_pytest_fail():
    if x > 0:
        return 1
    pytest.fail("oof")


def noreturn_pytest_skip():
    if x > 0:
        return 1
    pytest.skip("oof")


def noreturn_pytest_xfail():
    if x > 0:
        return 1
    pytest.xfail("oof")


def noreturn_pytest_xfail_2():
    if x > 0:
        return 1
    py_xfail("oof")


def end_of_statement():
    def example():
        if True:
            return ""


    def example():
        if True:
            return ""


    def example():
        if True:
            return ""  # type: ignore


    def example():
        if True:
            return ""  ;


    def example():
        if True:
            return "" \
                ;  # type: ignore


def end_of_file():
    if False:
        return 1
    x = 2 \



# function return type annotation NoReturn
def bar_no_return_annotation() -> NoReturn:
    abort()

def foo(x: int) -> int:
    if x == 5:
        return 5
    bar_no_return_annotation()


def foo(string: str) -> str:

    match string:
        case "a":
            return "first"
        case "b":
            return "second"
        case "c":
            return "third"
        case _:
            bar_no_return_annotation()


def foo() -> int:
    def baz() -> int:
        return 1

    if baz() > 3:
        return 1
    bar_no_return_annotation()



# function return type annotation typing_extensions.Never
def bar_never_annotation() -> typing_extensions.Never:
    abort()

def foo(x: int) -> int:
    if x == 5:
        return 5
    bar_never_annotation()


def foo(string: str) -> str:

    match string:
        case "a":
            return "first"
        case "b":
            return "second"
        case "c":
            return "third"
        case _:
            bar_never_annotation()


def foo() -> int:
    def baz() -> int:
        return 1

    if baz() > 3:
        return 1
    bar_never_annotation()


# The rule shouldn't generate a diagnostic for functions where one branch
# calls a nested function annotated with `NoReturn` or `Never`.
# However, the rule isn't handling this case correctly yet.
# This is because looking up `bar` fails when analysing `foo` because
# the semantic model hasn't yet seen `bar`'s declaration.
# Supporting nested functions requires making this a deferred rule.
def foo(x: int) -> int:
    def bar() -> NoReturn:
        abort()
    if x == 5:
        return 5
    bar()