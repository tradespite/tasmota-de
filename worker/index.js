// Serves the latest GitHub release over plain HTTP, because ESP8266 devices
// cannot use HTTPS for OTA updates.

const REPO = "tradespite/tasmota-de";
const FIRMWARE_FILE = /^tasmota[A-Za-z0-9-]*\.bin(\.gz)?$/;

export default {
  async fetch(request) {
    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response("Method not allowed\n", { status: 405, headers: { Allow: "GET, HEAD" } });
    }

    const file = new URL(request.url).pathname.slice(1);
    if (file === "") {
      return Response.redirect(`https://github.com/${REPO}`, 302);
    }
    if (!FIRMWARE_FILE.test(file)) {
      return new Response("Not found\n", { status: 404 });
    }

    const release = await fetch(`https://github.com/${REPO}/releases/latest/download/${file}`, {
      redirect: "follow",
    });
    if (!release.ok) {
      const status = release.status === 404 ? 404 : 502;
      return new Response("Firmware not available\n", { status });
    }

    // Devices need a Content-Length, which is only set for a complete body.
    const firmware = await release.arrayBuffer();
    return new Response(firmware, {
      headers: { "Content-Type": "application/octet-stream" },
    });
  },
};
