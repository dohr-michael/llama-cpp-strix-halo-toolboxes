# llama.cpp for AMD Strix Halo

An x86-64 ROCm toolbox for gfx1151. The runtime inherits [kyuz0/amd-strix-halo-toolboxes](https://hub.docker.com/r/kyuz0/amd-strix-halo-toolboxes) with ROCm 10 and builds llama.cpp v1.2.0 with the [kyuz0 compiler stage](https://github.com/kyuz0/amd-strix-halo-toolboxes/tree/b7be7f84bbf4873afb3271cbca2b278bbde48e63/toolboxes) and its grammar patch. It adds static FFmpeg and FFprobe 8.0.1 from [mwader/static-ffmpeg](https://github.com/mwader/static-ffmpeg). The runtime and FFmpeg use pinned digests. The compiler recipe and patch are verified by SHA-256. The RPC backend also needs librdmacm.so.1 from the Fedora 44 compiler stage. Model weights and the multimodal projector are supplied at runtime.

## Build and test

```sh
python3 prepare.py
docker build -f Dockerfile.generated -t llama-strix .
docker run --rm --network none -i --entrypoint /bin/sh llama-strix -es < smoke.sh
```

The smoke test checks the server executable and decodes a two-colour H.264 clip. GPU inference needs a separate test on the target hardware.

## Use

GitHub Actions publishes the tested image on main to `ghcr.io/dohr-michael/llama-cpp-strix-halo-toolboxes` with tags `rocm-fedora44` and `sha-<full commit>`. Pin the image digest for Kubernetes. Use the existing llama-server command, GPU device mounts and model arguments including `--mmproj` for video.

```sh
docker pull ghcr.io/dohr-michael/llama-cpp-strix-halo-toolboxes:rocm-fedora44
```

Pull requests run the build and smoke test only. The candidate/llama-v1.2.0 branch publishes only a commit tag for hardware validation. Update the upstream references in prepare.py and Dockerfile.runtime through a reviewed change.
