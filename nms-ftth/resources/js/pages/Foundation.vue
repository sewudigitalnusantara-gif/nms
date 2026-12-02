<script setup lang="ts">
import { Head } from '@inertiajs/vue3';

defineProps<{
    projectName: string;
    phase: string;
    displayTimezone: string;
}>();
</script>

<template>
    <Head title="Fondasi aplikasi" />
    <main class="min-h-screen bg-slate-100 px-5 py-12 text-slate-900 dark:bg-slate-950 dark:text-slate-100">
        <section class="mx-auto max-w-3xl rounded-2xl border border-slate-200 bg-white p-6 shadow-sm sm:p-10 dark:border-slate-800 dark:bg-slate-900">
            <p class="text-sm font-semibold tracking-wide text-sky-700 dark:text-sky-400">DEVELOPMENT ONLY · {{ phase }}</p>
            <h1 class="mt-4 text-3xl font-bold">{{ projectName }}</h1>
            <p class="mt-3 text-slate-600 dark:text-slate-300">Fondasi aplikasi Laravel, Inertia dan Vue. Halaman ini bukan dashboard monitoring.</p>
            <dl class="mt-8 grid gap-4 sm:grid-cols-2">
                <div class="rounded-lg border border-slate-200 p-4 dark:border-slate-700">
                    <dt class="text-sm text-slate-500 dark:text-slate-400">Integrasi perangkat</dt>
                    <dd class="mt-1 font-semibold">Belum diimplementasikan</dd>
                </div>
                <div class="rounded-lg border border-slate-200 p-4 dark:border-slate-700">
                    <dt class="text-sm text-slate-500 dark:text-slate-400">Zona waktu tampilan</dt>
                    <dd class="mt-1 font-semibold">{{ displayTimezone }}</dd>
                </div>
            </dl>
            <p class="mt-8 text-sm text-slate-600 dark:text-slate-300">Tidak ada data pelanggan, perangkat, atau statistik dummy. Autentikasi, database dan monitoring menyusul sesuai roadmap.</p>
        </section>
    </main>
</template>
