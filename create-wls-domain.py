# -*- coding: utf-8 -*-
from javax.management import ObjectName
import jarray

adminPass  = 'welcome1'
domainName = 'base_domain'
domainPath = '/u01/oracle/user_projects/domains/' + domainName

# ===== FASE 1: crear dominio desde plantilla =====
readTemplate('/u01/oracle/wlserver/common/templates/wls/wls.jar')

cd('Servers/AdminServer')
set('ListenAddress','')
set('ListenPort', 7001)

cd('/Security/base_domain/User/weblogic')
cmo.setPassword(adminPass)

setOption('OverwriteDomain','true')
writeDomain(domainPath)
closeTemplate()

# ===== FASE 2: reabrir dominio y crear JMS =====
readDomain(domainPath)

# 1) JMSServer
cd('/')
create('MyJMSServer', 'JMSServer')

# 2) JMS Module + Subdeployment + descriptor
cd('/')
create('MyJMSModule', 'JMSSystemResource')
cd('JMSSystemResources/MyJMSModule')
set('DescriptorFileName', 'jms/MyJMSModule-jms.xml')
create('MySubdeploy', 'SubDeployment')

# 3) Obtener el JMSResource via API (sin cd)
jmsRes = cmo.getJMSResource()  # <-- clave: no navegamos, lo pedimos al módulo

# 4) ConnectionFactory
jmsRes.createConnectionFactory('CF')
cf = jmsRes.lookupConnectionFactory('CF')
cf.setJNDIName('jms/ConnectionFactory')

# 5) Queue
jmsRes.createQueue('TestQueue')
q = jmsRes.lookupQueue('TestQueue')
q.setJNDIName('jms/TestQueue')
q.setSubDeploymentName('MySubdeploy')

# 6) Targeting offline
assign('JMSServer',         'MyJMSServer',             'Target', 'AdminServer')
assign('JMSSystemResource', 'MyJMSModule',             'Target', 'AdminServer')
assign('SubDeployment',     'MyJMSModule#MySubdeploy', 'Target', 'MyJMSServer')

# 7) Guardar dominio
updateDomain()
closeDomain()
exit()
