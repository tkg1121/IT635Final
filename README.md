# IT635 Final Project - MongoDB CMDB

This repository contains the MongoDB final version of the IT 635 CMDB project. It adapts the original CMDB idea to MongoDB by creating a document-based database with schema validation and a runnable `mongosh` setup script.

## Project Summary

The database is a Configuration Management Database (CMDB) designed to store configuration information collected from managed systems. It uses three MongoDB collections:

- `hosts`
- `users`
- `storage_volumes`

The main setup script creates the `cmdb_final` database, creates the collections, applies schema validation, creates indexes, and inserts a small sample dataset based on the live lab environment.

## Repository Layout

- [mongodb_final](mongodb_final): MongoDB setup script, validator test, and saved live outputs
- [ansible](ansible): the same live collection inventory and playbook structure used for the CMDB environment
- [app](app): a lightweight Python query demo that interfaces with MongoDB
- [sample_data](sample_data): snapshot data from the live lab used to shape the MongoDB sample documents
- [screenshots](screenshots): Proxmox and MongoDB command captures from the live environment
- [proposal.md](proposal.md): proposal text for the final project

## How To Run

Run the setup script from `mongosh`:

```bash
mongosh mongodb_final/setup_cmdb_mongodb.js
```

Or from inside the MongoDB shell:

```javascript
load("mongodb_final/setup_cmdb_mongodb.js")
```

Run the validation test:

```bash
mongosh mongodb_final/test_validation.js
```

## Optional Python Demo Interface

Set environment variables:

```bash
export CMDB_MONGO_URI=mongodb://127.0.0.1:27017/
export CMDB_MONGO_DB=cmdb_final
```

Install the dependency:

```bash
pip install -r requirements.txt
```

List the hosts:

```bash
python -m app.cli list-hosts
```

Show users for one host:

```bash
python -m app.cli show-users --host-id host-vm-117
```

Show storage for one host:

```bash
python -m app.cli show-storage --host-id host-vm-117
```

Example query:

```javascript
db.getSiblingDB("cmdb_final").hosts.find(
  {},
  { _id: 0, hostname: 1, primary_ip: 1, operating_system: 1, virtualization_type: 1 }
)
```

## Live Lab Context

The sample documents and verification outputs came from the live Proxmox lab environment on `172.18.0.100`, using:

- controller container: `111` (`it635-db`)
- managed container: `115` (`cmdb-ubuntu-ct`)
- managed container: `116` (`cmdb-debian-ct`)
- managed virtual machine: `117` (`cmdb-rocky-vm`)

## Screenshots

### Proxmox Guest Summary

![Proxmox guest summary](screenshots/01-proxmox-container-summary.png)

This screenshot shows the live controller container that hosted the MongoDB verification environment.

### Proxmox Controller Console

![Proxmox controller console](screenshots/02-proxmox-container-console.png)

This browser-based noVNC console was used to verify the live controller environment inside Proxmox.

### Proxmox Managed VM

![Proxmox managed VM](screenshots/03-proxmox-vm-console.png)

This screenshot shows one of the live guest systems used as the basis for the CMDB sample data.

### MongoDB Setup in Proxmox noVNC

![MongoDB setup in browser console](screenshots/07-browser-mongo-collections.png)

This browser-based noVNC capture shows the MongoDB setup script being run inside container `111` from the live Proxmox environment.

### MongoDB Validation in Proxmox noVNC

![MongoDB validation in browser console](screenshots/08-browser-mongo-validator.png)

This screenshot shows the validator test in the live console, including the failed invalid insert that proves schema validation is active.

### MongoDB Host Query in Proxmox noVNC

![MongoDB host query in browser console](screenshots/09-browser-mongo-hosts.png)

This query shows the host documents stored in the `cmdb_final.hosts` collection using the live lab sample data.

### MongoDB Setup Output

![MongoDB setup output](screenshots/10-mongo-collections-rendered-terminal.png)

This rendered terminal capture shows the MongoDB setup script creating the collections and reporting the seeded document counts.

### MongoDB Validation Output

![MongoDB validation output](screenshots/11-mongo-hosts-validator-rendered-terminal.png)

This capture shows the schema validation test, including a successful valid insert and a failed invalid insert.

### MongoDB Host Query

![MongoDB host query](screenshots/12-mongo-hosts-find-rendered-terminal.png)

This query shows the sample host documents stored in the `hosts` collection.
