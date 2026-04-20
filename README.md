# Netops-Tools

Refactor of lab configuration tools to adjust for some scope creep and to incorporate existing tooling. 

The goal is to have a python module that can work with a topology built in Netbox and spin up the matching devices in a lab platform. 
The topology should exist in Netbox for the most part, typically built with Terraform, but the tooling will incorporate a `pynetbox` wrapper for importing a tenant by YAML.



