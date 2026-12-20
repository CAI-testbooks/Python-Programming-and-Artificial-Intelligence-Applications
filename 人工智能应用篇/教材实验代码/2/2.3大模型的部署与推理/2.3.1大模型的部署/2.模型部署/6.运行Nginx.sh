docker build -f Dockerfile.nginx -t nginx-lb .
docker run -itd -p 8000:80 --network vllm_nginx -v ./nginx_conf/:/etc/nginx/conf.d/ nginx-lb
