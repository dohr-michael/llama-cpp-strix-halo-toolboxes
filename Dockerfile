# The runtime stays on the Qwen overlay's ROCm and llama.cpp build.
FROM docker.io/mwader/static-ffmpeg:8.0.1@sha256:252705ff88532fa338e7065c21792756552f8fe7c212f84bc503d3c340689594 AS video
FROM docker.io/kyuz0/amd-strix-halo-toolboxes@sha256:fe9aaedccfcf5e0006f0019fc393e3696ac7f9d500f330f08984dcaf2e2b7340
COPY --from=video /ffmpeg /ffprobe /usr/local/bin/
RUN command -v llama-server && ffprobe -version && ffmpeg -version
