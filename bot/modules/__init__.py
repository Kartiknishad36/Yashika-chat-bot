import glob
from os.path import basename, dirname, isfile


def __list_modules():
    paths = glob.glob(dirname(__file__) + "/*.py")
    return sorted(
        basename(f)[:-3]
        for f in paths
        if isfile(f) and f.endswith(".py") and not f.endswith("__init__.py")
    )


ALL_MODULES = __list_modules()
__all__ = ALL_MODULES + ["ALL_MODULES"]
