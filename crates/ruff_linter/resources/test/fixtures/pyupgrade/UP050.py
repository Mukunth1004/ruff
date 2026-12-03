class A(
    metaclass=type
):
    ...


class A(
    metaclass=type
    #
):
    ...


class A(
    #
    metaclass=type
):
    ...


class A(
    metaclass=type,
    #
):
    ...


class A(
    #
    metaclass=type,
    #
):
    ...


class B(
    A,
    metaclass=type,
):
    ...


class B(
    A,
    # comment
    metaclass=type,
):
    ...


class A(
    metaclass=type  # comment
    ,
):
    ...
