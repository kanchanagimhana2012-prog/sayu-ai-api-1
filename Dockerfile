FROM ghcr.io/ggml-org/llama.cpp:server

CMD ["-hf", "Gimhana201/Sayu_API", "--host", "0.0.0.0", "--port", "10000", "-c", "1024", "--alias", "sayu-qwen", "--no-webui"]
