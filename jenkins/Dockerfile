# image ของ Jenkins สำหรับวิชานี้: Jenkins LTS + docker CLI + plugin ที่ต้องใช้ + ค่าตั้งค่าแบบ JCasC
# ทุกเครื่องจึงได้ Jenkins หน้าตาเดียวกัน ไม่ต้องคลิกตั้งค่าเองทีละหน้า
FROM jenkins/jenkins:2.580.2-lts-jdk21

# docker CLI (+ buildx ที่ docker build ต้องใช้ และ compose ไว้ใช้บทที่ 6) คัดลอกจาก image ทางการของ Docker
# Jenkins จะสั่ง Docker ของเครื่องเราผ่าน /var/run/docker.sock ที่ mount เข้ามา (docker-outside-of-docker)
COPY --from=docker:29.9.3-cli /usr/local/bin/docker /usr/local/bin/docker
COPY --from=docker:29.9.3-cli /usr/local/libexec/docker/cli-plugins/ /usr/local/libexec/docker/cli-plugins/

# ให้ git ยอมอ่าน repo ที่ mount มาจากเครื่องเรา แม้เจ้าของไฟล์จะไม่ใช่ user jenkins
USER root
RUN git config --system --add safe.directory '*'
USER jenkins

# ติดตั้ง plugin ตามรายการใน plugins.txt (pin เวอร์ชันไว้ทุกตัว)
COPY plugins.txt /usr/share/jenkins/ref/plugins.txt
RUN jenkins-plugin-cli --plugin-file /usr/share/jenkins/ref/plugins.txt

# ค่าตั้งค่าทั้งหมดของ Jenkins (user, สิทธิ์, job) อยู่ในไฟล์เดียว
COPY casc.yaml /usr/share/jenkins/ref/casc.yaml
ENV CASC_JENKINS_CONFIG=/usr/share/jenkins/ref/casc.yaml
# -Djenkins.install.runSetupWizard=false : ข้ามหน้าติดตั้งครั้งแรก (JCasC สร้าง admin ให้แล้ว)
# -Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true : ยอมให้ดึงโค้ดจาก repo บนเครื่อง (file://) ได้
ENV JAVA_OPTS="-Djenkins.install.runSetupWizard=false -Dhudson.plugins.git.GitSCM.ALLOW_LOCAL_CHECKOUT=true"
