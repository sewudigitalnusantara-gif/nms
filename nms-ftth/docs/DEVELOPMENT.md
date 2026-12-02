# Development — S0-003-A

Status: source scaffold implemented; dependency resolution and runtime validation BLOCKED in current workspace. Not production-ready. No authentication, collectors, database migrations, Reverb or Compose yet. `/` is a development-only Inertia page, `/up` framework liveness only, not database or network health. Do not publish this checkout. Never use `/var/www/html/nms-ftth` or any served root for source or secrets.

## Requirements
PHP 8.4 with ctype, curl, dom, fileinfo, filter, hash, mbstring, openssl, pcre, PDO, session, tokenizer, XML, XMLWriter, simplexml and other extensions required by actual Composer resolution; PDO MySQL at S0-004. Composer 2, Node 24 LTS, npm, Git, access to Packagist and npm registries. Node 22.12+ also permitted by manifest for isolated development; target remains 24. No installation on owner infrastructure authorized.

## Initial dependency resolution (only new isolated non-root checkout)

```bash
php -v
php -m
composer --version
node --version
npm --version
composer validate --strict --no-check-lock
composer update --no-interaction --prefer-dist
npm install --no-audit --no-fund
composer check-platform-reqs
composer audit
npm audit
```

Review and commit both generated lockfiles after checks; no manual lockfile fabrication or ignoring platform requirements. Subsequent installations use `composer install` and `npm ci`, not update. Do not run installation as root or in existing LXC. Audit findings require review before release. Never import production credentials into dev.

For a **new** development checkout only, create a private `.env` with file-backed sessions/cache and synchronous queue; this is an explicitly temporary no-database smoke profile, not a stack change. Existing .env is not overwritten by the following script. Stop if it already exists and verify that it is strictly local, contains no production targets or secrets, and has the same overrides.

```bash
python3 - <<'ENV'
from pathlib import Path
import os
p = Path('.env')
values = {'APP_ENV':'local','APP_URL':'http://127.0.0.1:8080','SESSION_DRIVER':'file','CACHE_STORE':'file','QUEUE_CONNECTION':'sync','BROADCAST_CONNECTION':'null'}
lines = Path('.env.example').read_text().splitlines()
with os.fdopen(os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as f:
    for line in lines:
        key = line.split('=', 1)[0]
        f.write((key+'='+values[key] if key in values else line)+'\n')
ENV
php artisan key:generate
npm run types:check
npm run build
composer test
php artisan route:list
php artisan serve --host=127.0.0.1 --port=8080
```

Do not run key:generate on an existing deployment; it invalidates encrypted data. In a second local terminal, `curl --fail http://127.0.0.1:8080/up` and open `http://127.0.0.1:8080/` in a local browser. Expected: HTTP 200, page titled Fondasi aplikasi, no fake customer/device status. Feature tests expect local/testing access, production denial, liveness and disabled integration flags. Test-only key in phpunit.xml is public and deterministic, not a deployment credential. Do not run migrations or connect to database or devices here. Stop server with Ctrl+C. Rollback source-only changes via separate checkout of previous bundle/commit; preserve local changes and never delete data.

## S0-003-B acceptance
Resolve compatible stable dependencies, commit real composer.lock/package-lock.json; validate platform requirements and audits; execute PHPUnit, TypeScript, Vite build, route list, local HTTP and browser smoke. Record actual outputs. S0-003 DONE only after gates pass. S0-004 remains separate for MariaDB/Redis/Reverb/Docker with pinned images and isolated network. S0-002-G stays IN_PROGRESS independent of scaffold. No production deployment authorized.

References: https://laravel.com/docs/13.x/installation ; https://laravel.com/docs/13.x/deployment ; https://github.com/laravel/blank-vue-starter-kit ; https://vite.dev/blog/announcing-vite8 . Version constraints are candidates, not a solved compatibility graph.
