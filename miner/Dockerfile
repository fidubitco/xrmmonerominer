# Lightweight XMRig Miner - Optimized for Intel CPUs
FROM ubuntu:22.04 AS builder

# Install dependencies
RUN apt-get update && apt-get install -y \
    git build-essential cmake libuv1-dev libssl-dev libhwloc-dev \
    && rm -rf /var/lib/apt/lists/*

# Clone and build XMRig
WORKDIR /tmp
RUN git clone https://github.com/xmrig/xmrig.git && \
    cd xmrig && \
    mkdir build && cd build && \
    cmake .. -DWITH_HWLOC=ON && \
    make -j$(nproc)

# Runtime stage - minimal image
FROM ubuntu:22.04

# Install runtime dependencies only
RUN apt-get update && apt-get install -y \
    libhwloc15 libuv1 curl \
    && rm -rf /var/lib/apt/lists/*

# Copy binary from builder
COPY --from=builder /tmp/xmrig/build/xmrig /usr/local/bin/xmrig

# Create non-root user for security
RUN useradd -m -u 1000 miner

# Set up working directory
WORKDIR /home/miner
RUN chown -R miner:miner /home/miner

USER miner

# Health check endpoint (with Bearer token)
HEALTHCHECK --interval=60s --timeout=10s --start-period=30s --retries=3 \
    CMD curl -f -H "Authorization: Bearer fiduminer2024" http://localhost:8080/1/summary || exit 1

ENTRYPOINT ["xmrig"]
CMD ["--config=/home/miner/config.json"]
