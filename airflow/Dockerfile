FROM apache/airflow:2.8.1

USER root


RUN apt-get update && apt-get install -y \
    curl \
    tar \
    procps \
    openjdk-17-jdk && \
    apt-get clean


ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH=$PATH:$JAVA_HOME/bin

RUN curl -fSL -o /tmp/spark.tgz \
    https://archive.apache.org/dist/spark/spark-3.5.1/spark-3.5.1-bin-hadoop3.tgz \
    && tar -xzf /tmp/spark.tgz -C /opt/ \
    && mv /opt/spark-3.5.1-bin-hadoop3 /opt/spark \
    && rm /tmp/spark.tgz

RUN mkdir -p /opt/spark/jars && \
    curl -L -o /opt/spark/jars/hadoop-aws-3.3.4.jar \
    https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-aws/3.3.4/hadoop-aws-3.3.4.jar && \
    curl -L -o /opt/spark/jars/aws-java-sdk-bundle-1.12.262.jar \
    https://repo1.maven.org/maven2/com/amazonaws/aws-java-sdk-bundle/1.12.262/aws-java-sdk-bundle-1.12.262.jar

ENV SPARK_HOME=/opt/spark
ENV PATH=$PATH:/opt/spark/bin


USER airflow


COPY requirements.txt /requirements.txt

RUN pip install --no-cache-dir -r /requirements.txt