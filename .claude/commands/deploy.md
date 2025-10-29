---
description: Run pre-deployment checks and deploy to staging or production
argument-hint: [staging|production]
---

# Deployment

Run comprehensive pre-deployment checks and deploy to the specified environment.

**Target Environment:** $ARGUMENTS

## Pre-Deployment Checklist

Before deploying, verify:

1. **Tests**
   - [ ] All tests passing
   - [ ] Coverage meets threshold (>80%)
   - [ ] No skipped tests
   - [ ] Integration tests passing

2. **Code Quality**
   - [ ] Linter passing (no errors)
   - [ ] Type checking passing
   - [ ] No security vulnerabilities (npm audit / safety)
   - [ ] No TODO/FIXME in critical paths

3. **Documentation**
   - [ ] CHANGELOG updated
   - [ ] API docs updated (if API changed)
   - [ ] README reflects changes
   - [ ] Migration guides (if breaking changes)

4. **Configuration**
   - [ ] Environment variables documented
   - [ ] Database migrations ready
   - [ ] Feature flags configured
   - [ ] Secrets rotated (if needed)

5. **Monitoring**
   - [ ] Health check endpoint working
   - [ ] Logging configured
   - [ ] Error tracking enabled
   - [ ] Metrics collection ready

## Deployment Steps

### Staging Deployment

1. Run test suite
2. Build production bundle
3. Run database migrations (staging DB)
4. Deploy to staging server
5. Run smoke tests
6. Verify health checks
7. Test critical user flows

### Production Deployment

**⚠️ PRODUCTION DEPLOYMENT - EXTRA CAUTION**

1. Verify staging deployment successful
2. Create git tag for release
3. Backup production database
4. Enable maintenance mode (if applicable)
5. Run database migrations (production DB)
6. Deploy to production servers
7. Monitor error rates closely (15 minutes)
8. Verify critical functionality
9. Disable maintenance mode
10. Announce deployment in team channel

## Rollback Plan

If issues detected:

1. Immediately revert to previous version
2. Rollback database migrations if needed
3. Clear caches
4. Notify team
5. Investigate and fix
6. Redeploy when ready

## Post-Deployment

- [ ] Monitor error rates for 30 minutes
- [ ] Check performance metrics
- [ ] Verify key user flows
- [ ] Update status page
- [ ] Post in team channel

**IMPORTANT:** Never deploy directly to production without testing in staging first.

Do you want to proceed with deploying to **$ARGUMENTS**?
