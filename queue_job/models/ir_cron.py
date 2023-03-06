# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

import logging

from odoo import api, fields, models, _
from odoo.tools.config import config

_logger = logging.getLogger(__name__)


class ir_cron(models.Model):
    """ Model describing cron jobs (also called actions or tasks).
    """

    # TODO: perhaps in the future we could consider a flag on ir.cron jobs
    # that would cause database wake-up even if the database has not been
    # loaded yet or was already unloaded (e.g. 'force_db_wakeup' or something)
    # See also odoo.cron

    _inherit = "ir.cron"

    node_allow = fields.Char('Allow nodes')
    node_not_allow = fields.Char('Does not allow nodes')


    @classmethod
    def _process_job(cls, job_cr, job, cron_cr):
        conf = config.get('node')
        if conf:
            conf = conf.upper()
            # _logger.info("Processing %s\n%s", conf, job)

            if job.get('node_not_allow'):
                _logger.info("Disallow %s->%s", conf, ['ALL'] + job['node_not_allow'].upper().split(','))
                if 'ALL' in job['node_not_allow'].upper().split(',') \
                        or conf in job['node_not_allow'].upper().split(','):
                    return

            if job.get('node_allow'):
                _logger.info("Allow %s->%s", conf, job['node_allow'].upper().split(','))
                if 'ALL' in job['node_allow'].upper().split(',') \
                        or conf in job['node_allow'].upper().split(','):
                    return super()._process_job(job_cr, job, cron_cr)
        else:
            super()._process_job(job_cr, job, cron_cr)
