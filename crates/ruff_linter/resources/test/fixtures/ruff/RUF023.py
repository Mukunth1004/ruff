##################################
# Messier multiline definitions...
##################################

class Klass4:
    # comment0
    __slots__ = ("d", "a",  # comment1
            # comment2
            "f", "b",
                                            "strangely",  # comment3
                # comment4
        "formatted",
        # comment5
    )  # comment6
    # comment7

    __slots__ = [  # comment0
        # comment1
        # comment2
        "dx", "cx", "bx", "ax"  # comment3
        # comment4
        # comment5
        # comment6
    ]  # comment7
