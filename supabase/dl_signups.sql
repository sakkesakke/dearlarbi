-- Dear Larbi website: early-access sign-ups (applied to Supabase project zslzbfbqrtfpvgbjhssd).
-- Table is locked (RLS on, no policies). The site can only call dl_join(), which validates and rate-limits.
create table if not exists public.dl_signups (
  id bigint generated always as identity primary key,
  email text not null,
  role text not null default 'family',
  lang text not null default 'en',
  consent_at timestamptz not null default now(),
  created_at timestamptz not null default now(),
  constraint dl_email_ok check (char_length(email) <= 254 and email ~* '^[^@\s]+@[^@\s]+\.[^@\s]+$'),
  constraint dl_role_ok check (role in ('family','professional','person','other')),
  constraint dl_lang_ok check (lang ~ '^[a-z]{2}$')
);
create unique index if not exists dl_signups_email_uq on public.dl_signups (lower(email));
alter table public.dl_signups enable row level security;
revoke all on public.dl_signups from anon, authenticated;
-- See the migration "dearlarbi_signups" for the dl_join() function.
