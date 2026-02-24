FROM ubuntu:22.04

# INSTRUCTIONS: 
# Edit this file to set a permanent Environment Variable.
# Variable Name: APP_MODE
# Value: production

COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /root/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution

CMD ["/bin/bash"]
