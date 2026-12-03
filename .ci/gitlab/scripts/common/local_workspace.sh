# Sourced after both checkouts, with CI_PROJECT_DIR pointing at the local workspace.
export SPACK_USER_CACHE_PATH="${CI_PROJECT_DIR}/tmp/_user_cache"
export TMPDIR="${CI_PROJECT_DIR}/tmp"
mkdir -p "${TMPDIR}" "${SPACK_USER_CACHE_PATH}/cache"

# Keep the same relative layout so generated environment includes remain valid.
# Only these paths are transferred; checkouts, bootstrap installs and build stages stay local.
SPACK_CI_TRANSFER_PATHS="jobs_scratch_dir tmp/_user_cache/cache/patches tmp/_user_cache/cache/providers tmp/_user_cache/cache/tags"

# Copy each existing transfer path from $1 to $2, failing if any copy failed.
transfer_paths() {
    rc=0
    for path in $SPACK_CI_TRANSFER_PATHS; do
        [ -d "$1/${path}" ] || continue
        mkdir -p "$2/${path}" && cp -Rp "$1/${path}/." "$2/${path}/" || rc=1
    done
    return "$rc"
}
transfer_paths "${SPACK_CI_SHARED_PROJECT_DIR}" "${CI_PROJECT_DIR}"

finish_local_workspace() {
    status=$?
    trap - EXIT
    # GitLab after_script runs in a new shell, so aggregate before removing the local install tree.
    if [ -n "${SPACK_JOB_SPEC_DAG_HASH:-}" ]; then
        "${SPACK_CI_SPACK_ROOT}/bin/spack" python \
            "${SPACK_CI_PACKAGES_ROOT}/.ci/gitlab/scripts/common/aggregate_package_logs.spack.py" \
            --prefix "${SPACK_CI_SPACK_ROOT}/opt/spack" --log install_times.json \
            "${SPACK_ARTIFACTS_ROOT}/user_data/install_times.json" || true
    fi
    # Preserve the original job failure if there was one.
    if ! transfer_paths "${CI_PROJECT_DIR}" "${SPACK_CI_SHARED_PROJECT_DIR}" && [ "$status" -eq 0 ]; then
        status=1
    fi
    # Do not remove the workspace if persistence failed or the job needs debugging.
    if [ "$status" -eq 0 ]; then
        cd "${SPACK_CI_SHARED_PROJECT_DIR}" || exit 1
        rm -rf "${CI_PROJECT_DIR}"
    fi
    exit "$status"
}
trap finish_local_workspace EXIT
