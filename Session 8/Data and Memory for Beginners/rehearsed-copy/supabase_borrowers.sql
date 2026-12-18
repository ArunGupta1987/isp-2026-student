-- The borrowers table, online. Paste into Supabase's SQL Editor and click Run. Safe to run again.
create table if not exists borrowers (
  id text primary key,
  name text,
  town text,
  joined date
);

-- Lock the table: nobody can read it through a web page until a rule says who may.
alter table borrowers enable row level security;

insert into borrowers (id, name, town, joined) values
  ('SME-7291', 'Yavatmal Cotton Traders', 'Yavatmal', '2024-04-02'),
  ('SME-7304', 'Wardha Steel Works', 'Wardha', '2024-09-17'),
  ('SME-7318', 'Sabarmati Agro Traders', 'Ahmedabad', '2025-01-06')
on conflict (id) do nothing;

select * from borrowers;
