FROM python:3.9-slim
COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution
WORKDIR /app
RUN pip install --upgrade pip
CMD ["/bin/bash"]
