package dev.auram.photon.compat.lpv;

import me.jellysquid.mods.sodium.client.gl.device.MultiDrawBatch;
import me.jellysquid.mods.sodium.client.render.chunk.LocalSectionIndex;
import me.jellysquid.mods.sodium.client.render.chunk.data.SectionRenderDataStorage;
import me.jellysquid.mods.sodium.client.render.chunk.region.RenderRegion;

import static org.lwjgl.system.MemoryUtil.memCopy;
import static org.lwjgl.system.Pointer.POINTER_SIZE;

/** Tracks the sections that contributed commands to the current Embeddium batch. */
final class TerrainReplayBatch {
    private final int[] sections = new int[RenderRegion.REGION_SIZE];
    private final int[] ends = new int[RenderRegion.REGION_SIZE];
    private final boolean[] included = new boolean[RenderRegion.REGION_SIZE];
    private MultiDrawBatch original;
    private MultiDrawBatch filtered;
    private long firstSection;
    private long stride;
    private int sectionCount, recordedDraws;

    void begin(MultiDrawBatch batch, SectionRenderDataStorage storage) {
        original = batch;
        firstSection = storage.getDataPointer(0);
        stride = storage.getDataPointer(1) - firstSection;
        sectionCount = recordedDraws = 0;
    }

    void record(MultiDrawBatch batch, long address, int from) {
        if (batch != original || batch.size == from) return;
        long offset = address - firstSection;
        if (stride <= 0 || offset < 0 || offset % stride != 0 || offset / stride >= sections.length
                || sectionCount == sections.length || recordedDraws != from) {
            reset();
            return;
        }
        sections[sectionCount] = (int) (offset / stride);
        ends[sectionCount++] = batch.size;
        recordedDraws = batch.size;
    }

    MultiDrawBatch filter(RasterLightVolume volume, long counts, long pointers, int draws, long baseVertices) {
        if (original == null || original.pElementCount != counts || original.pElementPointer != pointers
                || original.pBaseVertex != baseVertices || recordedDraws != draws) return null;
        boolean removed = false;
        for (int index = 0; index < sectionCount; index++) {
            int section = sections[index];
            included[index] = !volume.terrainSectionOutside(LocalSectionIndex.unpackX(section) * 16.0f + 8.0f,
                    LocalSectionIndex.unpackY(section) * 16.0f + 8.0f, LocalSectionIndex.unpackZ(section) * 16.0f + 8.0f);
            removed |= !included[index];
        }
        if (!removed) return null;
        if (filtered == null) filtered = new MultiDrawBatch(original.capacity());
        filtered.clear();
        int first = 0;
        int start = -1;
        for (int index = 0; index < sectionCount; index++) {
            if (included[index] && start < 0) {
                start = first;
            } else if (!included[index] && start >= 0) {
                copyDraws(start, first);
                start = -1;
            }
            first = ends[index];
        }
        if (start >= 0) copyDraws(start, draws);
        return filtered;
    }

    private void copyDraws(int first, int end) {
        int count = end - first;
        long source = first * (long) Integer.BYTES;
        long target = filtered.size * (long) Integer.BYTES;
        long bytes = count * (long) Integer.BYTES;
        memCopy(original.pElementCount + source, filtered.pElementCount + target, bytes);
        memCopy(original.pBaseVertex + source, filtered.pBaseVertex + target, bytes);
        memCopy(original.pElementPointer + first * (long) POINTER_SIZE,
                filtered.pElementPointer + filtered.size * (long) POINTER_SIZE, count * (long) POINTER_SIZE);
        filtered.size += count;
    }

    void reset() {
        original = null;
    }

    void close() {
        if (filtered != null) {
            filtered.delete();
            filtered = null;
        }
    }
}
