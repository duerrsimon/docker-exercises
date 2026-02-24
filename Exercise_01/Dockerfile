FROM ubuntu:22.04
RUN apt-get update && apt-get install -y make
COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution
WORKDIR /root
CMD ["/bin/bash"]
