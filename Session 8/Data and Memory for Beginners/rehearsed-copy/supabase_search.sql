-- Search by meaning, in miniature. Paste into Supabase's SQL Editor and click Run. Safe to run again.
-- Each passage has three hand-made numbers: how much it is about (paying late, sales growing, the owner).
-- In a real app an AI model makes the numbers, hundreds of them for each passage.
create extension if not exists vector with schema extensions;

create table if not exists passages (
  id int primary key,
  passage text,
  embedding vector(3)
);

alter table passages enable row level security;

insert into passages (id, passage, embedding) values
  (1, 'Customers paid 20 days late this year', '[0.9, 0.1, 0.0]'),
  (2, 'Sales grew by a third since last year', '[0.1, 0.9, 0.0]'),
  (3, 'The owner has run the firm for 15 years', '[0.0, 0.1, 0.9]')
on conflict (id) do nothing;

select id, passage, embedding from passages;
