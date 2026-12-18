# llama.cpp for AMD Strix Halo

An x86-64 ROCm toolbox for gfx1151. The runtime inherits [kyuz0/amd-strix-halo-toolboxes](https://hub.docker.com/r/kyuz0/amd-strix-halo-toolboxes) with ROCm 10 and llama.cpp b13004. It adds static FFmpeg and FFprobe 8.0.1 from [mwader/static-ffmpeg](https://github.com/mwader/static-ffmpeg). Both stages use pinned digests. Model weights and the multimodal projector are supplied at runtime.

## Build and test

```sh
docker build -t llama-strix .
docker run --rm --network none -i --entrypoint /bin/sh llama-strix -es < smoke.sh
```

The smoke test checks the server executable and decodes a two-colour H.264 clip. GPU inference needs a separate test on the target hardware.

## Use

GitHub Actions publishes the tested image on main to `ghcr.io/dohr-michael/llama-cpp-strix-halo-toolboxes` with tags `rocm-fedora44` and `sha-<full commit>`. Pin the image digest for Kubernetes. Use the existing llama-server command, GPU device mounts and model arguments including `--mmproj` for video.

```sh
docker pull ghcr.io/dohr-michael/llama-cpp-strix-halo-toolboxes:rocm-fedora44
```

Pull requests run the build and smoke test only. Update the upstream digests in Dockerfile through a reviewed change.
