FROM mambaorg/micromamba:1.5
USER root
COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /home/mambauser/.bashrc
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution
USER mambauser
WORKDIR /home/mambauser
CMD ["/bin/bash"]
