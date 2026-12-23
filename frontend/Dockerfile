FROM node:21-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm install --legacy-peer-deps
COPY . ./
RUN npm run build

FROM alpine:3.19
WORKDIR /app
RUN mkdir -p /app/result_build
COPY --from=build /app/build/. /app/result_build/