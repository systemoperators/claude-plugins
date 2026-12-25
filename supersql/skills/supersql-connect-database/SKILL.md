---
name: supersql-connect-database
description: "Database connection strings that work: Postgres on PlanetScale, Supabase, Neon, AWS RDS or your own server, the direct address or the pooler, TLS, a role that can only read, and each connection error with its fix. Use when the person wants to connect to a database, asks what their connection string or DATABASE_URL should be, looks for a SQL client or database client to connect with, or pastes an error such as \"password authentication failed\", \"connection refused\", \"timeout\" or \"too many connections\"."
---

# Connecting to a database

Never ask for a password or a whole connection string in the chat. Work from the host, the port and the error text, and tell the person to leave the password out: if they paste one, say that it is now in the chat and should be changed.

Supersql's tools here do not reach the person's own databases. To query one, they connect it in the Supersql app on their Mac (last section). The rest of this skill helps with any client, driver or framework.

## Read the string first

`postgresql://USER:PASSWORD@HOST:PORT/DATABASE?sslmode=verify-full`

- A password with `@`, `:`, `/`, `#`, `?` or `%` in it breaks the string unless each is percent-encoded (`@` is `%40`, `#` is `%23`). This is the most common cause of "could not translate host name" and of a password that is right but refused.
- `sslmode=require` encrypts but does not check who answers. `verify-full` also checks the certificate and the name, which is what a database reached over the internet needs. From Postgres 16's libpq, `sslrootcert=system` uses the computer's own trusted roots.
- No database name means a database with the user's name.

## Which address

| Provider | Direct | Pooler | Watch for |
|---|---|---|---|
| PlanetScale Postgres | port 5432 | port 6432, transaction mode | an IP allow list, when one is set |
| Supabase | `db.<ref>.supabase.co:5432` | `...pooler.supabase.com`: 6543 transaction, 5432 session | the direct address is IPv6 only without the IPv4 add-on; through the pooler the user is `postgres.<ref>` |
| Neon | `ep-....neon.tech` | the same name with `-pooler` | the first connection after a pause wakes the compute and takes longer |
| AWS RDS, Aurora | the instance's or cluster's endpoint, 5432 | RDS Proxy | the security group must allow the caller, and a private instance is reached only from inside its network |

- Direct: migrations, `pg_dump`, `CREATE INDEX CONCURRENTLY`, a desktop client, `LISTEN`, anything that uses `SET`, temporary tables or session advisory locks.
- Transaction pooler: web servers and serverless functions that open many short connections. Each transaction may get another server connection, so nothing set for the session survives. If a driver says `prepared statement "..." does not exist`, turn its prepared statements off, or use a pooler that tracks them.

## When it fails, find the step

A connection goes through five steps. The error says which one stopped, and every step before it is fine.

1. The name. "could not translate host name", "nodename nor servname": a typing mistake, or a special character in the password that cut the string short.
2. The network. "connection refused": the server is there and nothing listens on that port, so check 5432, 6432 or 6543. "timeout", "no route to host": a firewall, an allow list, a private network, or an address with only IPv6 on a network without it.
3. TLS. "certificate verify failed": give the client the provider's root certificate rather than turning the check off. "does not match host name": connect by the name the provider wrote. "no pg_hba.conf entry ... no encryption": the server takes only encrypted connections, so add `sslmode`.
4. Signing in. "password authentication failed": the wrong password, one reset since, or a user name without its `.<ref>`. "Tenant or user not found": Supabase's pooler with the wrong user or region. `role "x" does not exist`, `database "x" does not exist`: spelling, and capitals when it was made in quotes.
5. The first query. "permission denied for table": signed in, but with no `SELECT`; grant it (below). "remaining connection slots are reserved" or "too many clients already": see supersql-stuck-database.

## A role that can only read

For a client, a report or an assistant, make a role of its own instead of sharing the owner's. Hand over the SQL for the person to run as the owner; they choose the password and type it where the assistant does not see it.

```sql
CREATE ROLE reader LOGIN;
ALTER ROLE reader SET default_transaction_read_only = on;
GRANT USAGE ON SCHEMA public TO reader;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO reader;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO reader;
```

- Then `\password reader` in psql, which sends the password already hashed.
- The grants are what keep it from writing. `default_transaction_read_only` is a second guard that the role could switch off itself.
- The last line covers only tables made later by the role that ran it. When another role runs the migrations, say `ALTER DEFAULT PRIVILEGES FOR ROLE that_role ...`.
- Every table at once, on Postgres 14 and newer: `GRANT pg_read_all_data TO reader;`
- On Supabase and anywhere else with row level security, a role that no policy names sees no rows and gets no error.
- PlanetScale makes roles in its dashboard; choose one that inherits `pg_read_all_data`.

## In the Supersql app

Supersql is a SQL client for Mac, iPhone and iPad: New Connection takes a `postgresql://` string, a `DATABASE_URL=` line, a JDBC string, or the host, user and database on their own. It says which provider and pooler it read, keeps the password in the device's Keychain, and only reads until the person switches it to writes. If it cannot connect, it names the step that failed and one fix. PlanetScale has its own sign-in (supersql-planetscale). SQLite and DuckDB files open as they are (supersql-sqlite). The app does not connect to a MySQL database.

For Claude to query the person's own databases, the app has to be on their Mac: supersql-agents.

## Read more

- Connection strings: https://www.postgresql.org/docs/current/libpq-connect.html and TLS: https://www.postgresql.org/docs/current/libpq-ssl.html
- PlanetScale: https://planetscale.com/docs/postgres/connecting, its roles: https://planetscale.com/docs/postgres/connecting/roles
- Supabase: https://supabase.com/docs/guides/database/connecting-to-postgres
- Neon: https://neon.com/docs/connect/connect-from-any-app
