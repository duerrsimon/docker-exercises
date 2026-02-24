FROM python:3.9-slim
COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution
COPY requirements.txt /app/requirements.txt
WORKDIR /app
CMD ["/bin/bash"]
