# Docker exercises

This folder contains some exercise to practice managing python environments, docker and various other tasks for scientists. 

 
To start on GitHub select the plus icon and open the assitant to create a new codespace:
![](image.png)

Select the `duerrsimon/docker-exercises` repository

![](image-1.png)

Then execute the exercises in the terminal:

```
cd Exercise_01
docker build -t exercise1 .
docker run -it exercise1
```

For each exercise you can run the command `check_solution` inside the container to see whether the exercise was correctly completed.
