-- Applied 2026-12-14 to the shared Geopolcoins project.
-- Run dl_signups.sql first in a new environment. No outbound mail is sent.

alter table public.dl_signups add column if not exists consent_text text;
alter table public.dl_signups add column if not exists consent_version text;

create or replace function public.dl_join(p_email text,p_role text default 'family',p_lang text default 'en',p_consent boolean default false)
returns text language plpgsql security definer set search_path = '' as $fn$
declare permission_text text;
begin
 if p_consent is not true then return 'consent_required'; end if;
 if p_email is null or char_length(p_email)>254 or p_email !~* '^[^@\s]+@[^@\s]+\.[^@\s]+$' then return 'invalid_email'; end if;
 if coalesce(p_role,'') not in ('family','professional','person','other') then p_role:='other'; end if;
 if coalesce(p_lang,'') not in ('en','nl','fr','ar') then p_lang:='en'; end if;
 perform pg_advisory_xact_lock(172991,hashtext('public.dl_signups'));
 if (select count(*) from public.dl_signups where created_at>now()-interval '1 minute')>=20
  or (select count(*) from public.dl_signups where created_at>now()-interval '1 day')>=300 then return 'busy'; end if;
 permission_text:=case p_lang
 when 'nl' then 'Ik ga ermee akkoord dat Dear Larbi mijn e-mailadres bewaart om me te informeren over nieuwe functies. Ik kan altijd vragen om verwijderd te worden.'
 when 'fr' then 'J''accepte que Dear Larbi conserve mon e-mail pour m''informer des nouvelles fonctionnalités. Je peux demander à être retiré à tout moment.'
 when 'ar' then 'أوافق على أن يحتفظ Dear Larbi ببريدي الإلكتروني لإبلاغي بالميزات الجديدة. يمكنني طلب الحذف في أي وقت.'
 else 'I agree that Dear Larbi stores my email to tell me about new features. I can ask to be removed at any time.' end;
 insert into public.dl_signups(email,role,lang,consent_text,consent_version)
 values(trim(p_email),p_role,p_lang,permission_text,'dl-email-2026-12-14')
 on conflict(lower(email)) do nothing;
 return 'ok';
end $fn$;
revoke all on function public.dl_join(text,text,text,boolean) from public;
grant execute on function public.dl_join(text,text,text,boolean) to anon,authenticated;
