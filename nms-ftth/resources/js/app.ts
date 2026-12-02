import { createInertiaApp } from '@inertiajs/vue3';

void createInertiaApp({
    title: (title) => title ? `${title} — NMS FTTH` : 'NMS FTTH',
    progress: { color: '#0284c7' },
});
