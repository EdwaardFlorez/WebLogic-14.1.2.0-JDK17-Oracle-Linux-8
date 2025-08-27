#!/bin/bash
set -e
DOMAIN_HOME=/u01/oracle/user_projects/domains/base_domain
LOG=$DOMAIN_HOME/servers/AdminServer/logs/AdminServer.log

$DOMAIN_HOME/startWebLogic.sh &

echo "Esperando a RUNNING..."
until grep -q "Server state changed to RUNNING" "$LOG" 2>/dev/null; do
  sleep 5
done
echo "AdminServer RUNNING"

echo "Configurando JMS online..."
wlst.sh /u01/oracle/configure-jms-online.py || true

tail -f "$LOG"
