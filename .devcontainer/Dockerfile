FROM python:3.13.7-bookworm

ENV GOLANG_VERSION=1.23.1

RUN apt-get update && \
    apt-get install -y --no-install-recommends wget ca-certificates && \
    rm -rf /var/lib/apt/lists/* && \
    wget -q https://go.dev/dl/go${GOLANG_VERSION}.linux-amd64.tar.gz && \
    tar -C /usr/local -xzf go${GOLANG_VERSION}.linux-amd64.tar.gz && \
    rm go${GOLANG_VERSION}.linux-amd64.tar.gz && \
    wget -qO- https://astral.sh/uv/install.sh | sh

ENV PATH="/usr/local/go/bin:${PATH}"

RUN go install github.com/bootdotdev/bootdev@latest && \
    echo 'export PATH=$PATH:$HOME/go/bin' >> ~/.bashrc
