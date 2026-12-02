# Production container with Node.js + GCC/G++ (for live C++17 execution)
FROM node:20-alpine AS builder
WORKDIR /app

ENV NEXT_TELEMETRY_DISABLED=1
ENV NODE_OPTIONS="--max-old-space-size=2048"

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM node:20-alpine AS runner
WORKDIR /app

# Install C++17 compiler toolchain (g++ + standard headers including bits/stdc++.h)
RUN apk add --no-cache g++ libstdc++

ENV NODE_ENV=production
ENV NEXT_TELEMETRY_DISABLED=1
ENV PORT=3000
ENV HOSTNAME=0.0.0.0
ENV CPP_COMPILER_PATH=g++
ENV CPP_EXECUTION_ENABLED=true
ENV USER_DATA_DIR=/app/.data/users

COPY --from=builder /app/package*.json ./
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/next.config.ts ./next.config.ts
COPY --from=builder /app/src/content ./src/content

RUN mkdir -p /app/.data/users

EXPOSE 3000
CMD ["sh", "-c", "./node_modules/.bin/next start -p ${PORT:-3000} -H 0.0.0.0"]
