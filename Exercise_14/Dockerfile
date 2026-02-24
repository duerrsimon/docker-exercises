FROM mambaorg/micromamba:1.5
USER root

WORKDIR /home/mambauser
RUN apt-get update && apt-get install -y build-essential 
COPY instructions.txt /etc/motd
RUN echo "cat /etc/motd" >> /home/mambauser/.bashrc
COPY run.py .
COPY check_solution /usr/local/bin/check_solution
RUN chmod +x /usr/local/bin/check_solution


USER mambauser

RUN micromamba install -n base python=3.12 -c conda-forge


CMD ["/bin/bash"]
