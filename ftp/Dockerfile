ARG BUILD_FROM=ghcr.io/hassio-addons/base:22.0.0
# hadolint ignore=DL3006
FROM ${BUILD_FROM}

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# Setup base
# hadolint ignore=DL3003
RUN \
    apk add --no-cache --virtual .build-dependencies \
        gcc=15.2.0-r9 \
        linux-pam-dev=1.7.3-r0 \
        make=4.4.1-r4 \
        musl-dev=1.2.6-r7 \
    \
    && cd /tmp \
    && curl -fsSL -o libpam-pwdfile.tar.gz \
        https://deb.debian.org/debian/pool/main/libp/libpam-pwdfile/libpam-pwdfile_1.0.orig.tar.gz \
    && echo "5b8db1397cff9cadfd1bb96f53c134b787ab0e6a0fbedb71040541d340313ba2  libpam-pwdfile.tar.gz" \
        | sha256sum -c - \
    && tar xzf libpam-pwdfile.tar.gz --strip-components 1 \
    && make \
    && PAM_LIB_DIR=/usr/lib/security make install \
    && cd - \
    \
    && apk add --no-cache \
        openssl=3.5.10-r0 \
        vsftpd=3.0.5-r3 \
    \
    && apk del --no-cache --purge .build-dependencies \
    \
    && mkdir -p \
        /ftproot/empty \
        /ftproot/users \
        /etc/vsftpd/users \
    \
    && rm -f -r \
        /tmp/*

 # Copy root filesystem
COPY rootfs /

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
    maintainer="Franck Nijhof <opensource@frenck.dev>" \
    org.opencontainers.image.title="${BUILD_NAME}" \
    org.opencontainers.image.description="${BUILD_DESCRIPTION}" \
    org.opencontainers.image.vendor="Home Assistant Community Apps" \
    org.opencontainers.image.authors="Franck Nijhof <opensource@frenck.dev>" \
    org.opencontainers.image.licenses="MIT" \
    org.opencontainers.image.url="https://frenck.dev/home-assistant-apps" \
    org.opencontainers.image.source="https://github.com/${BUILD_REPOSITORY}" \
    org.opencontainers.image.documentation="https://github.com/${BUILD_REPOSITORY}/blob/main/README.md" \
    org.opencontainers.image.created=${BUILD_DATE} \
    org.opencontainers.image.revision=${BUILD_REF} \
    org.opencontainers.image.version=${BUILD_VERSION}
