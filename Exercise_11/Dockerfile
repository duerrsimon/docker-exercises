FROM python:3.9-slim

# INSTRUCTIONS:
# There is a file named 'config.json' in your local folder.
# Copy it into the container at the path: /app/config.json

COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution

WORKDIR /app
CMD ["/bin/bash"]
