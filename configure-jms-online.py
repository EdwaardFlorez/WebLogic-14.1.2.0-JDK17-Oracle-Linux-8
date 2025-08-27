# -*- coding: utf-8 -*-
from javax.management import ObjectName
import jarray, time

adminUser = 'weblogic'
adminPass = 'welcome1'
adminUrl  = 't3://localhost:7001'

connect(adminUser, adminPass, adminUrl)

edit(); startEdit()

# JMSServer
cd('/')
if not cmo.lookupJMSServer('MyJMSServer'):
    cmo.createJMSServer('MyJMSServer')
cd('/JMSServers/MyJMSServer')
set('Targets', jarray.array([ObjectName('com.bea:Name=AdminServer,Type=Server')], ObjectName))

# JMS Module
cd('/')
if not cmo.lookupJMSSystemResource('MyJMSModule'):
    cmo.createJMSSystemResource('MyJMSModule')
cd('/JMSSystemResources/MyJMSModule')
set('Targets', jarray.array([ObjectName('com.bea:Name=AdminServer,Type=Server')], ObjectName))

# Subdeployment
if not cmo.lookupSubDeployment('MySubdeploy'):
    cmo.createSubDeployment('MySubdeploy')
cd('/JMSSystemResources/MyJMSModule/SubDeployments/MySubdeploy')
set('Targets', jarray.array([ObjectName('com.bea:Name=MyJMSServer,Type=JMSServer')], ObjectName))

# Recursos dentro del módulo
cd('/JMSSystemResources/MyJMSModule/JMSResource/MyJMSModule')

# Connection Factory
if not cmo.lookupConnectionFactory('CF'):
    cmo.createConnectionFactory('CF')
cd('ConnectionFactories/CF'); set('JNDIName', 'jms/ConnectionFactory'); cd('../..')

# Queue
if not cmo.lookupQueue('TestQueue'):
    cmo.createQueue('TestQueue')
cd('Queues/TestQueue')
set('JNDIName', 'jms/TestQueue')
set('SubDeploymentName', 'MySubdeploy')

save(); activate(block='true')
disconnect()
exit()
