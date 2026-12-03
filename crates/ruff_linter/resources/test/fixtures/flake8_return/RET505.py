def fibo(n):
    if n<2:
        return n;
    else:
        last = 1;
        last2 = 0;



def bar6():
    if True:
        return
    else\
        :\
        # comment
        pass


def bar7():
    if True:
        return
    else\
        :  # comment
        pass


def bar9():
    if True:
        return
    else:\
        pass


# Regression test for: https://github.com/astral-sh/ruff/issues/9732
def sb(self):
    if self._sb is not None: return self._sb
    else: self._sb = '\033[01;%dm'; self._sa = '\033[0;0m';


def indent(x, y, w, z):
    if x:  # [no-else-return]
        a = 1
        return y
    else:
          # comment
        c = 3
        return z


def indent(x, y, w, z):
    if x:  # [no-else-return]
        a = 1
        return y
    else:
  # comment
        c = 3
        return z

def f():
	if True:
	 return True
	else:
	 return False


def has_untracted_files():
    if b'Untracked files' in result.stdout:
        return True
    else:
\
        return False
