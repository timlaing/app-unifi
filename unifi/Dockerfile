FROM ghcr.io/hassio-addons/unifi:5.3.2@sha256:9b1b59e7fcbe4d3d016782a5f6120753cd8a20252270f99eb231c05e3f338495 AS legacy_runtime
COPY build/collect-legacy-mongo-runtime /collect-legacy-mongo-runtime
RUN bash /collect-legacy-mongo-runtime

FROM ubuntu:18.04@sha256:152dc042452c496007f07ca9127571cb9c29697f42acbfad72324b2bb2e43c98 AS upgrade_runtime
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
# Ubuntu 18.04 is end-of-life, so these pins are final (Renovate skips them).
RUN \
    apt-get update \
    && apt-get install -y --no-install-recommends \
        ca-certificates=20230311ubuntu0.18.04.1 \
        curl=7.58.0-2ubuntu3.24 \
        libcurl4=7.58.0-2ubuntu3.24 \
        libssl1.0.0=1.0.2n-1ubuntu5.13 \
        libssl1.1=1.1.1-1ubuntu2.1~18.04.23
COPY build/collect-mongo-upgrade-runtimes /collect-mongo-upgrade-runtimes
RUN bash /collect-mongo-upgrade-runtimes

FROM ubuntu:26.04@sha256:065aa8626841f16057b78b027b464cd59c4fac36c204c72dcbf48d66f5fa8a96

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# hadolint ignore=DL3008
RUN \
    apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ca-certificates \
        curl \
        dbus \
        dbus-user-session \
        iproute2 \
        jq \
        libnginx-mod-http-js \
        nginx \
        passt \
        podman \
        procps \
        python3 \
        slirp4netns \
        socat \
        systemd \
        systemd-sysv \
        uidmap \
        xz-utils \
    && groupadd --gid 1001 uosserver \
    && useradd --uid 1001 --gid 1001 --home-dir /home/uosserver \
        --no-create-home --shell /bin/bash uosserver \
    && groupadd --system unifi \
    && useradd --system --gid unifi --no-create-home \
        --home-dir /usr/lib/unifi --shell /usr/sbin/nologin unifi \
    && mkdir -p /var/lib/unifi-os-app /usr/lib/unifi/data \
    && ln -s /var/lib/unifi-os-app/uos/home /home/uosserver \
    && ln -s /var/lib/unifi-os-app/uos/state /var/lib/uosserver \
    && mkdir -p /opt/unifi-os \
    && case "$(dpkg --print-architecture)" in \
        arm64) \
            url="https://fw-download.ubnt.com/data/unifi-os-server/35c8-linux-arm64-6.0.24-9879694c-4a03-5aaf-97fd-5882a7b19704.24-arm64"; \
            checksum="4326751100c0183d9e6703d6f16db752673a7ce5af2e0472b970e153a5f5b829" ;; \
        amd64) \
            url="https://fw-download.ubnt.com/data/unifi-os-server/e092-linux-x64-6.0.24-505c8a4f-4ea0-58f5-8d6b-51c934151388.24-x64"; \
            checksum="521b5ba4c627ad8a67e847a7bc935927db98892c2f93188a8f88f803df1cbcd4" ;; \
        *) echo "Unsupported architecture" >&2; exit 1 ;; \
    esac \
    && curl -fLsS --proto '=https' --proto-redir '=https' --retry 2 \
        "${url}" -o /opt/unifi-os/installer \
    && echo "${checksum}  /opt/unifi-os/installer" | sha256sum --check \
    && chmod 0755 /opt/unifi-os/installer \
    && echo "6.0.24" > /opt/unifi-os/version \
    && systemctl mask systemd-modules-load.service systemd-udevd.service \
        systemd-udevd-control.socket systemd-udevd-kernel.socket \
        systemd-tmpfiles-setup-dev.service systemd-tmpfiles-setup-dev-early.service tmp.mount \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Ubiquiti publishes no installer signature; the pinned SHA-256 values are the
# recorded fingerprints of the official downloads. A changed file fails the build.
COPY --from=legacy_runtime /legacy-runtime /opt/unifi-legacy-mongo
COPY --from=upgrade_runtime /upgrade-runtimes /opt/unifi-mongo
COPY rootfs /
RUN chmod 0755 /usr/local/bin/unifi-os-* /usr/lib/unifi/bin/mongod \
    && useradd --system --user-group --no-create-home --home-dir /nonexistent \
        --shell /usr/sbin/nologin unifi-port \
    && systemctl mask nginx.service console-getty.service getty.target getty@.service \
        serial-getty@.service systemd-remount-fs.service systemd-pstore.service \
    && systemctl enable unifi-os-bootstrap.service unifi-os-log.service unifi.service \
        unifi-os-shutdown-checkpoint.service \
        unifi-os-setup-notification.service \
        unifi-os-alert-notification.service unifi-os-alerts.path \
        unifi-os-setup-status.timer \
        unifi-os-ingress.service \
        unifi-os-port-alias@8443.service unifi-os-port-alias@8843.service \
        unifi-os-port-alias@10001.service

ENV container=docker
STOPSIGNAL SIGRTMIN+3
ENTRYPOINT ["/usr/local/bin/unifi-os-entrypoint"]

HEALTHCHECK --start-period=45m --interval=30s --timeout=20s --retries=3 \
    CMD ["/usr/local/bin/unifi-os-health"]

# Build arguments
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_DESCRIPTION
ARG BUILD_NAME
ARG BUILD_REF
ARG BUILD_REPOSITORY
ARG BUILD_VERSION

# Labels
LABEL \
    io.hass.name="${BUILD_NAME}" \
    io.hass.description="${BUILD_DESCRIPTION}" \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="addon" \
    io.hass.version=${BUILD_VERSION} \
    maintainer="Tim Laing" \
    org.opencontainers.image.title="${BUILD_NAME}" \
    org.opencontainers.image.description="${BUILD_DESCRIPTION}" \
    org.opencontainers.image.vendor="Tim Laing" \
    org.opencontainers.image.authors="Franck Nijhof <opensource@frenck.dev>; Tim Laing" \
    org.opencontainers.image.licenses="MIT" \
    org.opencontainers.image.url="https://github.com/timlaing/app-unifi" \
    org.opencontainers.image.source="https://github.com/${BUILD_REPOSITORY}" \
    org.opencontainers.image.documentation="https://github.com/${BUILD_REPOSITORY}/blob/main/README.md" \
    org.opencontainers.image.created=${BUILD_DATE} \
    org.opencontainers.image.revision=${BUILD_REF} \
    org.opencontainers.image.version=${BUILD_VERSION}
