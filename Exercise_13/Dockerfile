FROM python:3.11-slim

RUN apt-get update && apt-get install -y git && apt-get clean

COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc

WORKDIR /root/project

COPY src ./src
COPY .pre-commit-config.yaml .
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution
RUN git init
RUN pip install pre-commit
RUN pre-commit install
RUN git config --global user.email "you@example.com"
RUN git config --global user.name "Your Name"
RUN git add .pre-commit-config.yaml
RUN git commit -m "add precommit"
CMD ["/bin/bash"]
