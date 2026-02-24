FROM alpine:latest
RUN apk add --no-cache bash
COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution
RUN mkdir -p /data/app
WORKDIR /root
CMD ["/bin/bash"]
