import ms from 'ms';import Queue from 'yocto-queue';const q=new Queue();q.enqueue(ms('1h'));console.log('esm',q.size);
