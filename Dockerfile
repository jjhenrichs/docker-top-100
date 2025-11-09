# Dockerfile, Image, Container
# Dockerfile -> blueprint for building Images
# Images  -> template for building containers
# Containers -> a running process that has your project in it

# Specifiy the image to use
FROM python

# Add the file to the container
ADD main.py .

#Install 3rd party libraries
RUN pip install requests beautifulsoup4

# Executable Command
CMD ["python", "./main.py"]