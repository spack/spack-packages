# Source from CI_PROJECT_DIR after this repository is cloned into
# ${SPACK_CI_LOCAL_ROOT}/packages and before clone_spack.sh runs.
#
# CI_PROJECT_DIR (shared storage) keeps only what GitLab moves
# between jobs: artifacts (jobs_scratch_dir) and misc_cache. Both
# git checkouts and the rest of the user cache live within tmpfs
# under SPACK_CI_LOCAL_ROOT and are symlinked back into CI_PROJECT_DIR
# so the relative paths from write_dotenv.py and the concrete
# environment includes resolve correctly. Jobs should use GIT_STRATEGY:
# empty, so CI_PROJECT_DIR starts clean and the symlinks never collide.
if [ -z "${SPACK_CI_LOCAL_ROOT:-}" ]; then
    echo "setup_local_workspace.sh: SPACK_CI_LOCAL_ROOT is not set" >&2
    return 1
fi

# Link .ci/tmp, not .ci/tmp/spack: clone_spack.sh skips cloning if .ci/tmp/spack exists.
mkdir -p "${SPACK_CI_LOCAL_ROOT}/ci-tmp" "${CI_PROJECT_DIR}/.ci"
ln -s "${SPACK_CI_LOCAL_ROOT}/ci-tmp" "${CI_PROJECT_DIR}/.ci/tmp"

# Most of user cache should reside within tmpfs, except misc_cache which
# is passed from generate to build jobs as an artifact and thus must stay
# on shared storage.
mkdir -p "${CI_PROJECT_DIR}/tmp/_user_cache/cache" "${SPACK_CI_LOCAL_ROOT}/_user_cache"
ln -s "${CI_PROJECT_DIR}/tmp/_user_cache/cache" "${SPACK_CI_LOCAL_ROOT}/_user_cache/cache"
export SPACK_USER_CACHE_PATH="${SPACK_CI_LOCAL_ROOT}/_user_cache"

# This repository was cloned locally; expose it at the paths the rest of CI expects.
for entry in "${SPACK_CI_LOCAL_ROOT}"/packages/* "${SPACK_CI_LOCAL_ROOT}"/packages/.[!.]*; do
    name=$(basename "$entry")
    case "$name" in .git|.ci) continue ;; esac
    ln -s "$entry" "${CI_PROJECT_DIR}/${name}"
done
for entry in "${SPACK_CI_LOCAL_ROOT}"/packages/.ci/*; do
    name=$(basename "$entry")
    [ "$name" = "tmp" ] && continue
    ln -s "$entry" "${CI_PROJECT_DIR}/.ci/${name}"
done

# after_script runs in a new container (and under Jacamar, on the login node) and cannot see
# the local install tree or the load this job produced, so report system load and
# aggregate install logs before this shell exits instead.
on_exit() {
    status=$?
    trap - EXIT
    cat /proc/loadavg || true
    grep 'MemTotal\|MemFree' /proc/meminfo || true
    if [ -n "${SPACK_JOB_SPEC_DAG_HASH:-}" ]; then
        cd "${CI_PROJECT_DIR}" && "${SPACK_CI_SPACK_ROOT}/bin/spack" python \
            "${SPACK_CI_PACKAGES_ROOT}/.ci/gitlab/scripts/common/aggregate_package_logs.spack.py" \
            --prefix "${SPACK_CI_SPACK_ROOT}/opt/spack" --log install_times.json \
            "${SPACK_ARTIFACTS_ROOT}/user_data/install_times.json" || true
    fi
    exit "$status"
}
trap on_exit EXIT
