# -*- coding: utf-8 -*-
adminPass  = 'welcome1'
domainName = 'base_domain'
domainPath = '/u01/oracle/user_projects/domains/' + domainName

readTemplate('/u01/oracle/wlserver/common/templates/wls/wls.jar')

cd('Servers/AdminServer')
set('ListenAddress','')
set('ListenPort', 7001)

cd('/Security/base_domain/User/weblogic')
cmo.setPassword(adminPass)

setOption('OverwriteDomain','true')
writeDomain(domainPath)
closeTemplate()
exit()
