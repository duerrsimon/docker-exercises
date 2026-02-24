FROM python:latest

# INSTRUCTIONS:
# This project is old and crashes on the latest Python.
# Change the base image to use Python 3.7 (slim version).

COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution

WORKDIR /app
CMD ["/bin/bash"]
