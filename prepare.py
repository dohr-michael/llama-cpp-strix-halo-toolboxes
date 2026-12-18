"""Generate the compiler stage from the pinned kyuz0 recipe, preserving gfx1151 flags."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

KYUZ_REV = "b7be7f84bbf4873afb3271cbca2b278bbde48e63"
BASE = f"https://raw.githubusercontent.com/kyuz0/amd-strix-halo-toolboxes/{KYUZ_REV}/toolboxes/"


def get(filename, digest):
    with urlopen(BASE + filename, timeout=60) as response:
        data = response.read()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"Unexpected digest for {filename}")
    return data.decode()


def render(recipe):
    compiler, boundary, _ = recipe.partition("# helper")
    if not boundary or "-DAMDGPU_TARGETS=gfx1151" not in compiler or "-DGGML_HIP=ON" not in compiler:
        raise ValueError("Unexpected kyuz0 builder")
    compiler = compiler.replace("ARG BRANCH=master", "ARG BRANCH=master")
    compiler = compiler.replace('${REPO} .', '${REPO} . && git checkout --detach 9bd3b96119d01ed10b26b7946d049c4a040a7d97 && test "$(git rev-parse HEAD)" = "9bd3b96119d01ed10b26b7946d049c4a040a7d97"')
    if "9bd3b96119d01ed10b26b7946d049c4a040a7d97" not in compiler:
        raise ValueError("Missing version check")
    return compiler


if __name__ == "__main__":
    recipe = get("Dockerfile.rocm-10.0", "659bac0570dd7e48abe0236cc695d1d0e0fa909c14096cb00e15fad037dff7cb")
    patch = get("llama-grammar.patch", "1f1f4c69af78c4c634995721dac87a9fe44eba838c892f1b46bdc8c258ebdb06")
    Path("llama-grammar.patch").write_text(patch)
    Path("Dockerfile.generated").write_text(render(recipe) + Path("Dockerfile.runtime").read_text())
