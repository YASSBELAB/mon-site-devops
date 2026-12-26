
FROM nginx:alpine

COPY index.html /usr/share/nginx/html/index.html
COPY about.html /usr/share/nginx/html/about.html
COPY style.css /usr/share/nginx/html/style.css

EXPOSE 80
