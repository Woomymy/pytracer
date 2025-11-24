from cisconf import *

set_mode(ExecutionMode.Configure_Term)

reset_access_list('101')
access_list('101', 'remark "Strategies 1 2 et 3"')
# Pas d'accès SSH vers gestion
access_list('101', 'deny tcp 10.40.0.1 0.0.0.255 10.20.0.1 0.0.0.255 eq 22')
# Pas d'accès HTTP(s) vers serveur 1
access_list('101', 'deny tcp 10.40.0.1 0.0.0.255 host 172.16.1.2 eq 80')
access_list('101', 'deny tcp 10.40.0.1 0.0.0.255 host 172.16.1.2 eq 443')
# Pas de ping vers opérations et gestion
access_list('101', 'deny icmp 10.40.0.1 0.0.0.255 10.20.0.1 0.0.0.255 echo')
access_list('101', 'deny icmp 10.40.0.1 0.0.0.255 10.30.0.1 0.0.0.255 echo')
# Autoriser les autres requêtes
access_list('101', 'permit ip any any')

# Pas de ping de opérations vers ventes
reset_access_list('102')
access_list('102', 'remark "Stratégie 4"')
access_list('102', 'deny icmp 10.30.0.1 0.0.0.255 10.40.0.1 0.0.0.255 echo')
access_list('102', 'permit ip any any')

with interface('G0/0/1.40'):
    ip_access_group('101', AccessGroupMode.In)

with interface('G0/0/1.30'):
    ip_access_group('102', AccessGroupMode.In)

print_config()
