# MongoDB Final Project Proposal

For my final project, I plan to build a MongoDB-based Configuration Management Database (CMDB) that stores configuration data collected from managed systems. This project is a NoSQL version of my midterm idea, where the goal is to automatically track important system details such as hostname, IP address, operating system, storage information, and local user accounts.

The database will use at least three collections: `hosts`, `users`, and `storage_volumes`. The `hosts` collection will store system-level information for each machine, the `users` collection will store local user account information associated with a host, and the `storage_volumes` collection will store partition and usage details for each host. I will apply MongoDB schema validation to at least one collection, most likely the `hosts` collection, to require fields such as hostname, IP address, operating system, and last seen timestamp.

My submission will include a JavaScript setup file that can be run from the MongoDB shell to create the database, collections, and validation rules. If time allows, I may also include a small amount of sample data so the structure is easier to demonstrate.
