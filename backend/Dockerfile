FROM golang:1.24-alpine AS builder

WORKDIR /src

COPY . .

RUN go mod tidy

RUN CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -o /app/backend ./cmd

FROM alpine:3.20

WORKDIR /app

COPY --from=builder /app/backend /app/backend
COPY .env /app/.env

EXPOSE 8080

CMD ["/app/backend"]
