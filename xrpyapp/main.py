"""Label printer."""
from xrpylib.core import kit_pad, kit_wrap
import xrpylib.core as kc


def run(label):
    return kit_wrap(kit_pad(label, 8))


def tidy(label):
    return kc.kit_pad(kc.kit_trim(label), 4)


if __name__ == "__main__":
    print(run("a"), tidy(" b "))
