FROM python:3.9-slim
RUN apt-get update && apt-get install -y procps htop
COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution
COPY multithreaded.py /app/multithreaded.py
WORKDIR /app
CMD ["/bin/bash"]
