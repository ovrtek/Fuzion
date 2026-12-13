// Fuzion Engine test prelude: the part of Krom's native API that Iron's
// data loaders reach (Krom.loadBlob), served from disk for Node.js.
// Any other Krom call fails loudly so the test never silently skips work.
'use strict';
const fs = require('fs');

const implemented = {
	loadBlob(path) {
		let data;
		try {
			data = fs.readFileSync(path);
		}
		catch (e) {
			return null; // Krom returns null for a missing file
		}
		return data.buffer.slice(data.byteOffset, data.byteOffset + data.byteLength);
	},
	log(s) {
		console.log(String(s));
	},
};

globalThis.Krom = new Proxy(implemented, {
	get(target, key) {
		if (key in target) return target[key];
		return () => { throw new Error('Krom.' + String(key) + ' is not available in the Iron loader test'); };
	},
});

// node krom_stub.js <compiled test js> <cases json>
const compiled = process.argv[2];
process.argv.splice(2, 1);
require(require('path').resolve(compiled));
