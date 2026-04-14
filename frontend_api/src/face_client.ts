/**
 * TypeScript face-API wrapper.
 *
 * DESIGNED TO TRIGGER:
 *   - AI-001 (biometric_libs): imports `@vladmandic/face-api`
 *   - Contributes additional AI-009 signal via `public_space` / `cctv`
 *     / `real_time` strings inside the 200-line window.
 */

import * as faceapi from "@vladmandic/face-api";

export const deployment = {
    venue: "public_space",
    source: "cctv",
    mode: "real_time",
    purpose: "surveillance",
};

export async function detect(image: ImageData) {
    return faceapi.detectAllFaces(image as any);
}
