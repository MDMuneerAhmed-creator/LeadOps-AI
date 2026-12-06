create table if not exists public.workflow_locks (
   lock_name  text primary key,
   owner_id   text not null,
   created_at timestamptz not null default now()
);