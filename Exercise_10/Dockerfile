FROM python:3.9-slim

# INSTRUCTIONS:
# Currently, this container starts in the root directory (/).
# Change the Dockerfile so that the container starts inside /usr/src/app

COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution

CMD ["/bin/bash"]
