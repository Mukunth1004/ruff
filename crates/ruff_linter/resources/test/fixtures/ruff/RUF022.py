__all__ = (
    "d0",
    "c0",  # a comment regarding 'c0'
    "b0",
    # a comment regarding 'a0':
    "a0"
)

##########################################
# Messier multiline __all__ definitions...
##########################################

# comment0
__all__ = ("d", "a",  # comment1
           # comment2
           "f", "b",
                                        "strangely",  # comment3
            # comment4
    "formatted",
    # comment5
)  # comment6
# comment7

__all__.extend(  # comment0
    # comment1
    (  # comment2
        # comment about foo
        "foo",  # comment about foo
        # comment about bar
        "bar"  # comment about bar
        # comment3
    )  # comment4
)  # comment2

__all__.extend(  # comment0
    # comment1
    [  # comment2
        # comment about foo
        "foo",  # comment about foo
        # comment about bar
        "bar"  # comment about bar
        # comment3
    ]  # comment4
)  # comment2

# The fixer retains comments around multiline export entries and delimiters.
