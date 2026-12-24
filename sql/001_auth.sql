-- Run this once in the Supabase dashboard: SQL Editor > New query > Run.

begin;

create table public.users (
    id uuid primary key default gen_random_uuid(),
    email text not null unique,
    password_hash text not null,
    created_at timestamptz not null default now()
);

-- Block access with the public key. The backend's secret key still works.
alter table public.users enable row level security;
grant select, insert, update, delete on public.users to service_role;

-- Link each todo to its owner. Deleting a user also deletes their todos.
-- Todos created before this change keep an empty user_id and are hidden in the app.
alter table public.todos
    add column user_id uuid references public.users (id) on delete cascade;

create index todos_user_id_idx on public.todos (user_id);

commit;
