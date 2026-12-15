FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive
ENV PATH="/usr/games:${PATH}"

RUN apt-get update && apt-get install -y --no-install-recommends \
    fortune-mod \
    fortunes-min \
    cowsay \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -u 10001 appuser

WORKDIR /app

COPY --chown=appuser:appuser wisecow.sh .

RUN chmod +x wisecow.sh \
    && chown appuser:appuser /app

USER appuser

EXPOSE 4499

CMD ["./wisecow.sh"]
