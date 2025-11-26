FROM node:20 AS build
WORKDIR /app

COPY package*.json ./
RUN npm install -g @angular/cli \
    && npm install --legacy-peer-deps

COPY . .
RUN ng build --configuration production

FROM nginx:alpine
COPY --from=build /app/dist/prestamos-web/browser /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]