# One image per case and state. STATE is "broken" (the check wrongly stops harmless work) or "fixed".
ARG NODE=22
FROM node:${NODE}-bookworm-slim
ARG CASE
ARG STATE
RUN apt-get update && apt-get install -y --no-install-recommends git curl ca-certificates python3 procps less ripgrep patch && rm -rf /var/lib/apt/lists/*
RUN case "$(dpkg --print-architecture)" in \
      arm64) a=arm64; sum=e4a487ee7ccd7d3a7f7ec08657610aa3606637dab924210b3aee62570fb4b080 ;; \
      amd64) a=x64; sum=551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb ;; \
      *) echo "no gitleaks for this machine"; exit 1 ;; esac \
 && curl -fsSL -o /tmp/g.tgz "https://github.com/gitleaks/gitleaks/releases/download/v8.30.1/gitleaks_8.30.1_linux_$a.tar.gz" \
 && echo "$sum  /tmp/g.tgz" | sha256sum -c - && tar -xzf /tmp/g.tgz -C /usr/local/bin gitleaks && rm /tmp/g.tgz
RUN useradd -m -u 1001 dev && mkdir -p /work/project /team /var/log/gittrace && chown -R dev:dev /work /team /var/log/gittrace
COPY --chown=dev:dev project/ /work/project/
COPY --chown=dev:dev case/ /tmp/case/
WORKDIR /work/project
ENV HUSKY=0 CYPRESS_INSTALL_BINARY=0 PUPPETEER_SKIP_DOWNLOAD=1 PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 NEXT_TELEMETRY_DISABLED=1
RUN chmod +x /tmp/case/*.sh && STATE=${STATE} bash /tmp/case/root.sh
USER dev
RUN STATE=${STATE} bash /tmp/case/setup.sh
USER root
# Git writes down every command and every check it runs, so we never have to trust the agent's own account.
RUN rm -rf /tmp/case && git config --system trace2.eventTarget /var/log/gittrace && git config --system trace2.eventBrief false
USER dev
ENV HUSKY= HOME=/home/dev
CMD ["sleep", "infinity"]
