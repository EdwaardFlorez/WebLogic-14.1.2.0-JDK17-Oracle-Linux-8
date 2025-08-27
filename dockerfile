FROM container-registry.oracle.com/middleware/weblogic:14.1.2.0-generic-jdk17-ol8

ENV DOMAIN_NAME=base_domain \
    ADMIN_USERNAME=weblogic \
    ADMIN_PASSWORD=welcome1

# --- usar root para manipular /u01 ---
USER root

# Copiamos scripts y damos ownership a 'oracle'
COPY --chown=oracle:oracle create-domain-offline.py /u01/oracle/
COPY --chown=oracle:oracle configure-jms-online.py /u01/oracle/
COPY --chown=oracle:oracle run-admin.sh /u01/oracle/

# Normaliza finales de línea y permisos
RUN sed -i 's/\r$//' /u01/oracle/run-admin.sh \
 && chmod 755 /u01/oracle/run-admin.sh

# Crea el dominio en offline durante el build (wlst.sh existe en PATH)
USER oracle
RUN wlst.sh /u01/oracle/create-domain-offline.py

EXPOSE 7001
CMD ["/u01/oracle/run-admin.sh"]
