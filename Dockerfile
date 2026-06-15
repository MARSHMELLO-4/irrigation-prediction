#dockerfile is the instruction to build a Docker image
#use python:3.8-slim as base image
FROM python:3.11-slim

#set the working directory in the container
WORKDIR /app

#copy the requirements.txt file into the container at /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#copy the rest of the application code into the container 
COPY . .

#expose the application port since we are using fastapi so port 8000 is used
EXPOSE 8000

#command to run the application using uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0","--port","8000"]

 