FROM nginx:alpine
RUN rm /etc/nginx/conf.d/default.conf

# Старый сертификат истёк. Создаём сертификат для localhost сразу внутри образа.
# Ключ не нужно хранить в репозитории или вручную создавать перед запуском.
RUN apk add --no-cache openssl \
    && mkdir -p /etc/nginx/ssl \
    && openssl req -x509 -nodes -newkey rsa:2048 -days 365 \
        -keyout /etc/nginx/ssl/localhost.key \
        -out /etc/nginx/ssl/localhost.crt \
        -subj "/CN=localhost" \
        -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" \
    && chmod 600 /etc/nginx/ssl/localhost.key

COPY nginx.conf /etc/nginx/conf.d/default.conf
